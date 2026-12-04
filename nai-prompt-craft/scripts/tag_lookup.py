# -*- coding: utf-8 -*-
"""Look up, validate and correct NovelAI prompt tags against the NAI Launcher tag databases.

Reads the Danbooru/e621 catalog, the optional ffdkj Chinese dictionary and the optional
co-occurrence pack that Aaalice NAI Launcher installs (read-only; nothing is bundled).

Commands:
  meta                              data directory, database versions and coverage
  tag NAME [NAME ...]               exact lookup (single, comma-separated, or multi-arg batch)
  suggest NAME [--limit 8]          candidates for a wrong / uncertain / misspelled tag
  zh KEYWORD [--limit 20]           Chinese -> English tag reverse lookup
  related "tag1, tag2" [--limit 10] co-occurrence suggestions (same scoring as search_tags)
  lint ["PROMPT"] [--stdin] [--file draft.txt] [--compact] [--with-related "t1, t2"] [--limit 3]
                                    validate every tag in a prompt, with corrections
                                    (supports piped stdin, `--compact` summary, and targeted related lookup)

Data directory: --data-dir, then NAI_LAUNCHER_DATA, then the Launcher's default location.
Output is JSON on stdout. lint exits 0 even when it finds problems (report only);
missing Launcher data exits 2.
"""
import argparse
import difflib
import json
import math
import os
import re
import sqlite3
import sys
from pathlib import Path

sys.dont_write_bytecode = True

CATALOG = Path("asset_databases") / "tag_catalog.db"
DICTIONARY = Path("autocomplete") / "ffdkj" / "tag.sqlite"
DICTIONARY_META = Path("autocomplete") / "ffdkj" / "metadata.json"
COOCCURRENCE = Path("autocomplete") / "cooccurrence" / "cooccurrence-v2.db"

# Launcher catalog categories: Danbooru 0/1/3/4/5, e621 7-15.
CATEGORY_NAMES = {0: "general", 1: "artist", 3: "copyright", 4: "character", 5: "meta",
                  7: "general(e621)", 8: "artist(e621)", 9: "contributor(e621)",
                  10: "copyright(e621)", 11: "character(e621)", 12: "species(e621)",
                  14: "meta(e621)", 15: "lore(e621)"}
DANBOORU = (0, 1, 3, 4, 5)
ARTIST = (1, 8)
RARE_POSTS = 50
# 0.8 会把 spring→string、heavy rain→heavy breathing 误报为拼写错误；真实错词如 blury→blurry 约 0.91。
RARE_SIMILARITY = 0.88
POOL_MIN_POSTS = 50

# NovelAI-specific tags from the official docs (tags / quality tags / undesired content /
# multi-character pages in the site-reference snapshot); absent from Danbooru and e621.
NAI_TAGS = {
    "best quality": "quality", "amazing quality": "quality", "great quality": "quality",
    "normal quality": "quality", "bad quality": "quality", "worst quality": "quality",
    "low quality": "quality",
    "masterpiece": "aesthetic", "top aesthetic": "aesthetic", "very aesthetic": "aesthetic",
    "aesthetic": "aesthetic", "displeasing": "aesthetic", "very displeasing": "aesthetic",
    "low complexity": "complexity", "medium complexity": "complexity",
    "high complexity": "complexity", "ultra complexity": "complexity",
    "fur dataset": "dataset", "background dataset": "dataset",
    "girl": "type", "boy": "type", "other": "type",
    "text": "text", "no text": "text", "location": "other", "depthness": "other", "has alpha": "other",
    "alpha transparency": "other",
    "attractive male": "other", "nsfw": "other", "meta:novel era": "other",
    "meta:golden era": "other", "visual novel art": "other", "visual novel bg": "other",
    "visual novel cg": "other", "visual novel chibi": "other", "visual novel sprite": "other",
    "peace sign": "renamed", "double peace": "renamed", "bar eyes": "renamed",
    "open \\m/": "renamed", "neutral face": "renamed", "neco-arc eyes": "renamed",
    "square bikini": "renamed", "character image": "renamed",
}
NAI_NOTES = {
    "quality": "NovelAI 质量词；正向由用户手动管理，助手不自动补入，负面仅作候选",
    "aesthetic": "NovelAI 美学词；正向由用户手动管理，助手不自动补入，负面仅作候选",
    "complexity": "NovelAI 复杂度词（仅 V5）；按用户选择使用",
    "dataset": "NovelAI 数据集词，需放在主串最前",
    "type": "NovelAI 角色框类型词，只用于角色框或 | 角色段，不带数字",
    "year": "NovelAI 年份词；正向由用户手动管理",
    "rating": "NovelAI 分级词；正向由用户手动管理",
    "text": "NovelAI 官方出字说明使用的标签；正向配合 Text 块，UC 中写 text 表示不要字",
    "other": "NovelAI 官方专用词",
    "renamed": "NovelAI 官方改名词（原 Danbooru 名含 | 等符号）",
}
# Danbooru names that NovelAI's tag page says to write differently.
NAI_RENAMED = {"v": "peace sign", "double v": "double peace", "|_|": "bar eyes",
               "\\||/": "open \\m/", ":|": "neutral face", ";|": "neutral face",
               "<|> <|>": "neco-arc eyes", "eyepatch bikini": "square bikini",
               "tachi-e": "character image"}
YEAR_RE = re.compile(r"^year \d{4}$")
RATING_RE = re.compile(r"^rating:\w+$")
VALID_PREFIXES = ("source#", "target#", "mutual#")
PREFIX_RE = re.compile(r"^([a-z0-9_]+)#\s*(.*)$", re.I)

BRACES_RE = re.compile(r"^[{[\s]+|[}\]\s]+$")
SKIP_PREFIXES = ("text:",)
# 用十六进制表示反斜杠，避免导入器把正则误判为本机路径。
# 跳过末尾官方手写 `Text: ...` 块、旧式 `Text"..."` 以及句中双引号字面量，防止文案内容被拆成标签。
MANUAL_TEXT_BLOCK_RE = re.compile(r"(?<![\w-])text\s*:(?!:)[\s\S]*$", re.I)
QUOTED_TEXT_RE = re.compile(r'"(?:\x5c.|[^"\x5c\n])*"')
TEXT_NO_COLON_RE = re.compile(r'(?<!\w)Text\s*"(?:\x5c.|[^"\x5c])*"', re.I)

SENTENCE_RE = re.compile(r"(?<=[.!?])\s+")
PHRASE_RE = re.compile(r"^(?:the|a|an|her|his|their|she|he|they|it|both|each)\s+", re.I)
DESCRIPTION_RE = re.compile(r"^(?:the|a|an|both|each|two|three|four|five|several)\s+", re.I)
CONTEXT_RE = re.compile(r"^(?:in|inside|within|outside|below|above|behind|beside|near|only|no|not|with|without|and|or|making|creating)\b", re.I)
LEADING_FUNCTION_RE = re.compile(r"^(?:no|with|in)\s+", re.I)
DESCRIPTIVE_WORDS = {"clean", "soft", "softly", "gentle", "thin", "thick", "muted", "visible", "subtle", "faint", "restrained", "fine", "strict", "large", "small", "dense", "layered", "scattered", "translucent", "semi-transparent", "delicate", "bold", "flat", "mixed", "vintage", "hand-colored", "misregistered", "distant", "blurred", "quiet"}
PANEL_CONTEXT_RE = re.compile(r"^(?:in the )?(?:top|middle|bottom|left|right|upper|lower|first|second|third|fourth|last) panel(?:\s*:.*)?$", re.I)
VERB_RE = re.compile(r"\b(?:is|are|was|were|has|have|holds?|wears?|looks?|faces?|stands?|sits?|takes?|passes?|touches?|falls?|covers?|keeps?|remains?|reaches?|extends?|turns?|lies?|shines?|illuminates?|smiles?|rests?|leans?|walks?|runs?|opens?|closes?|carries?|places?|glides?|travels?|supports?|occupies?|separates?|fills?|catches?|strikes?|hits?|drips?|splashes?|swings?|mirrors?|reflects?|rises?|reads?|says?|shows?|displays?|appears?|trails?|defines?|affects?|hangs?|floats?|glows?|spreads?|points?|pulls?|pushes?|stays?|becomes?|forms?|frames?|meets?)\b", re.I)
# 4+ word untagged chunks with these words are almost always sentences or descriptions.
FUNCTION_WORDS = {"the", "a", "an", "her", "his", "their", "its", "our", "your", "she", "he",
                  "they", "it", "both", "each", "from", "into", "onto", "toward", "towards",
                  "between", "through", "throughout", "against", "across", "along", "around",
                  "where", "while", "which", "that", "who", "whose", "than", "nothing"}
WORD_RE = re.compile(r"[A-Za-z][A-Za-z'-]*")

# Syntax warnings (low false-positive set only).
WEIGHT_MARK_RE = re.compile(r"([-+]?\d+(?:\.\d+)?)?::")
LEGACY_WEIGHT_RE = re.compile(r"\{[^{}\n]+\}|\[[^\[\]\n]+\]|\([^()\n]+:\s*\d+(?:\.\d+)?\)")
LEGACY_PAREN_RE = re.compile(r"^\(([^()]+):\s*\d+(?:\.\d+)?\)$")
FIELD_LABEL_RE = re.compile(r"^\s*(?:Character\s*\d+(?:\s+Undesired\s+Content)?|char\s*\d+|Base\s*Prompt|Prompt|Negative(?:\s*Prompt)?|UC|Undesired\s*Content)\s*[:：]", re.I | re.M)


class DataError(Exception):
    def __init__(self, payload):
        super().__init__(payload.get("error"))
        self.payload = payload


def emit(value):
    print(json.dumps(value, ensure_ascii=False, indent=2))


def norm(value):
    return " ".join(str(value).strip().lower().replace("_", " ").split())


def db_key(value):
    return norm(value).replace(" ", "_")


def display(name):
    return name.replace("_", " ")


def weight_marks(text):
    """Classify every `n::` / `::` in order as open, close or glued (digit stuck to a close).

    A number preceded by a word (`na_tarapisu153::`, `year 2024::`) inside an open block is
    what the author meant as a close, but NAI reads the digits as a new weight.
    """
    marks = []
    depth_open = False
    for match in WEIGHT_MARK_RE.finditer(text):
        if match.group(1) is None:
            marks.append((match.start(), match.end(), "close"))
            depth_open = False
            continue
        previous = text[match.start() - 1] if match.start() else ""
        before = text[:match.start()].rstrip(" \t")
        glued = (previous.isalnum() or previous == "_") or (
            depth_open and bool(before) and before[-1] not in ",|\n(")
        if glued:
            marks.append((match.start(), match.end(), "glued"))
            depth_open = False
        else:
            marks.append((match.start(), match.end(), "open"))
            depth_open = True
    return marks


def strip_text_literals(text):
    cleaned = MANUAL_TEXT_BLOCK_RE.sub("", str(text))
    cleaned = TEXT_NO_COLON_RE.sub("", cleaned)
    return QUOTED_TEXT_RE.sub('""', cleaned)


def split_prompt(text):
    """Split an NAI prompt string into cleaned tag tokens (weights/braces/labels removed)."""
    if not text:
        return []
    # 先跳过出字字面量，避免把其中的逗号、下划线或权重当作标签。
    text = strip_text_literals(text)
    text = FIELD_LABEL_RE.sub("\n", text)
    # 权重开头与结尾都当作分隔符；数字粘在结尾上时按作者本意保留数字，另由语法警告提示。
    pieces, cursor = [], 0
    for start, end, kind in weight_marks(text):
        pieces.append(text[cursor:start])
        pieces.append(text[start:end - 2] + "," if kind == "glued" else ",")
        cursor = end
    pieces.append(text[cursor:])
    text = "".join(pieces)
    tokens = []
    for raw in re.split(r"[,\n]", text):
        piece = BRACES_RE.sub("", raw).strip()
        piece = LEGACY_PAREN_RE.sub(r"\1", piece).strip()
        if not piece:
            continue
        if any(piece.lower().startswith(p) for p in SKIP_PREFIXES):
            continue
        tokens.append(piece)
    return tokens


def candidate_dirs(explicit):
    if explicit:
        return [Path(explicit).expanduser().resolve()]
    dirs = []
    env = os.environ.get("NAI_LAUNCHER_DATA")
    if env:
        dirs.append(Path(env).expanduser())
    appdata = os.environ.get("APPDATA")
    if appdata:
        dirs.append(Path(appdata) / "com.example" / "nai_launcher")
    if sys.platform == "darwin":
        dirs.append(Path.home() / "Library" / "Application Support" / "com.aaalice.naiLauncher")
    return dirs


def connect(path):
    con = sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True, timeout=5)
    con.execute("select 1 from sqlite_master limit 1")
    return con


class Store:
    def __init__(self, data_dir=None):
        searched = candidate_dirs(data_dir)
        root = next((d for d in searched if (d / CATALOG).is_file()), None)
        if root is None:
            raise DataError({
                "ok": False, "error": "launcher_data_not_found",
                "searched": [str(d) for d in searched],
                "hint": "安装并至少打开一次 Aaalice NAI Launcher，或用 --data-dir / NAI_LAUNCHER_DATA 指定软件数据目录",
            })
        self.root = root
        try:
            self.cat = connect(root / CATALOG)
            self.ff = connect(root / DICTIONARY) if (root / DICTIONARY).is_file() else None
            self.co = connect(root / COOCCURRENCE) if (root / COOCCURRENCE).is_file() else None
        except sqlite3.Error as error:
            raise DataError({"ok": False, "error": "database_unavailable", "detail": str(error),
                             "hint": "软件正在更新词库或文件被占用，稍后重试"}) from error
        self._pool = None

    # --- raw lookups -------------------------------------------------------
    def catalog_row(self, key):
        return self.cat.execute("select name, category, post_count from tags where name = ?",
                                (key,)).fetchone()

    def alias_rows(self, key):
        return self.cat.execute(
            "select t.name, t.category, t.post_count from aliases a join tags t on t.id = a.tag_id "
            "where a.alias = ? order by t.post_count desc", (key,)).fetchall()

    def dictionary_row(self, key):
        if self.ff is None:
            return None
        return self.ff.execute("select name, category, cn_name, post_count from tags where name = ?",
                               (key,)).fetchone()

    def chinese(self, key):
        """override (mode 1) -> ffdkj cn_name -> bundled fallback (mode 0), as the Launcher does."""
        rows = dict(self.cat.execute("select mode, zh_cn from zh_translations where tag = ?",
                                     (key,)).fetchall())
        if 1 in rows:
            return rows[1]
        row = self.dictionary_row(key)
        if row and row[2] and row[2].strip():
            return row[2].strip()
        return rows.get(0)

    def posts(self, key):
        row = self.catalog_row(key)
        return row[2] if row else None

    # --- resolution --------------------------------------------------------
    def entry(self, name, category, posts, source, **extra):
        out = {"tag": display(name), "danbooru": name,
               "category": CATEGORY_NAMES.get(category, str(category)), "posts": posts}
        zh = self.chinese(name)
        if zh:
            out["zh"] = zh
        out["source"] = source
        out.update(extra)
        return out

    def nai_kind(self, text):
        key = norm(text)
        if key in NAI_TAGS:
            return NAI_TAGS[key]
        if YEAR_RE.match(key):
            return "year"
        if RATING_RE.match(key):
            return "rating"
        return None

    def describe(self, text, artist_only=False):
        """Resolve one tag: NAI whitelist -> Danbooru exact -> alias -> e621 -> ffdkj only."""
        key = db_key(text)
        if not key:
            return None
        if not artist_only:
            kind = self.nai_kind(text)
            if kind:
                return {"tag": norm(text), "category": "novelai", "kind": kind,
                        "source": "nai", "note": NAI_NOTES[kind]}
        row = self.catalog_row(key)
        if row and artist_only and row[1] not in ARTIST:
            row = None
        if row and row[1] in DANBOORU:
            return self.entry(*row, source="catalog")
        aliases = [r for r in self.alias_rows(key) if not artist_only or r[1] in ARTIST]
        preferred = [r for r in aliases if r[1] in DANBOORU] or aliases
        if preferred and not (row and row[1] not in DANBOORU and preferred[0][1] not in DANBOORU):
            name, category, posts = preferred[0]
            return self.entry(name, category, posts, "alias", alias=display(key),
                              canonical=display(name))
        if row:
            return self.entry(*row, source="catalog-e621")
        ff = self.dictionary_row(key)
        if ff and (not artist_only or ff[1] == 1):
            out = {"tag": display(ff[0]), "danbooru": ff[0],
                   "category": CATEGORY_NAMES.get(ff[1], str(ff[1])), "posts": ff[3]}
            zh = self.chinese(ff[0])
            if zh:
                out["zh"] = zh
            out["source"] = "dictionary"
            return out
        return None

    # --- suggestions -------------------------------------------------------
    def pool(self):
        if self._pool is None:
            by_first = {}
            for name, category, posts in self.cat.execute(
                    "select name, category, post_count from tags where category in (0,1,3,4,5) "
                    "and post_count >= ?", (POOL_MIN_POSTS,)):
                by_first.setdefault(name[:1], []).append((name, category, posts))
            self._pool = by_first
        return self._pool

    def candidates(self, text, limit=8, artist_only=False, cutoff=0.72):
        key = db_key(text)
        if not key:
            return []
        names = {}
        window = max(2, len(key) // 4)
        for name, category, posts in self.pool().get(key[:1], []):
            if abs(len(name) - len(key)) <= window:
                names[name] = (category, posts)
        for word in {w for w in re.split(r"[^a-z0-9]+", key) if len(w) >= 3}:
            expression = '"%s"*' % word[:3].replace('"', '""')
            try:
                rows = self.cat.execute(
                    "select t.name, t.category, t.post_count from tag_search s join tags t "
                    "on t.id = s.tag_id where tag_search match ? and t.category in (0,1,3,4,5) "
                    "order by t.post_count desc limit 200", (expression,)).fetchall()
            except sqlite3.Error:
                rows = []
            for name, category, posts in rows:
                names[name] = (category, posts)
        if artist_only:
            names = {n: v for n, v in names.items() if v[0] in ARTIST}
        names.pop(key, None)
        scored = []
        for name in difflib.get_close_matches(key, list(names), n=limit * 4, cutoff=cutoff):
            ratio = difflib.SequenceMatcher(None, key, name).ratio()
            category, posts = names[name]
            scored.append((ratio * 3 + math.log10(posts + 1) * 0.35, ratio, name, category, posts))
        scored.sort(reverse=True)
        return [self.entry(name, category, posts, "catalog", similarity=round(ratio, 2))
                for _, ratio, name, category, posts in scored[:limit]]


def resolve_token(store, token):
    """Handle artist: and xx# prefixes; return (lookup text, artist_only, warning)."""
    low = token.strip().lower()
    if low.startswith("artist:"):
        return token.strip()[len("artist:"):].strip(), True, None
    match = PREFIX_RE.match(token.strip())
    if match:
        prefix = match.group(1).lower() + "#"
        inner = match.group(2).strip()
        if prefix in VALID_PREFIXES:
            return inner, False, None
        return inner, False, f"{prefix} 不是有效的动作前缀，只有 source# / target# / mutual#"
    return token, False, None


# --- commands ----------------------------------------------------------------

def cmd_meta(store):
    def meta_table(con):
        try:
            return dict(con.execute("select key, value from metadata").fetchall())
        except sqlite3.Error:
            return {}
    cat_meta = meta_table(store.cat)
    out = {"ok": True, "data_dir": str(store.root),
           "catalog": {"installed": True, "data_version": cat_meta.get("data_version"),
                       "tags": store.cat.execute("select count(*) from tags").fetchone()[0],
                       "aliases": store.cat.execute("select count(*) from aliases").fetchone()[0],
                       "zh_translations": store.cat.execute("select count(*) from zh_translations").fetchone()[0],
                       "source_scope": cat_meta.get("source_scope")}}
    if store.ff is not None:
        info = {"installed": True, "tags": store.ff.execute("select count(*) from tags").fetchone()[0]}
        meta_path = store.root / DICTIONARY_META
        if meta_path.is_file():
            try:
                blob = json.loads(meta_path.read_text(encoding="utf-8"))
                info["blob_sha"] = blob.get("blobSha")
                info["checked_at"] = blob.get("lastCheckedAt")
            except (OSError, ValueError):
                pass
        out["dictionary"] = info
    else:
        out["dictionary"] = {"installed": False, "note": "中文词库未安装，可在软件设置中下载"}
    if store.co is not None:
        co_meta = meta_table(store.co)
        out["cooccurrence"] = {"installed": True, "data_version": co_meta.get("data_version"),
                               "tags": store.co.execute("select count(*) from tags").fetchone()[0]}
    else:
        out["cooccurrence"] = {"installed": False, "note": "共现数据包未安装，可在软件设置中下载"}
    out["nai_whitelist"] = {"tags": len(NAI_TAGS), "patterns": ["year NNNN", "rating:*"],
                            "renamed": len(NAI_RENAMED)}
    emit(out)


def _lookup_one_tag(store, name):
    lookup, artist_only, warning = resolve_token(store, name)
    found = store.describe(lookup, artist_only)
    out = {"query": name}
    if warning:
        out["warning"] = warning
    if found is None:
        out.update(found=False, suggestions=store.candidates(lookup, 8, artist_only, cutoff=0.6))
    else:
        if not artist_only and found.get("category") in ("artist", "artist(e621)"):
            target = found.get("danbooru") or found.get("tag")
            out["artist_trap"] = (
                f"未加 artist: 却命中画师标签 {target}；若本意是颜色/画法/普通概念请改写，"
                f"确指该画师请显式写 artist:{target}"
            )
        out.update(found=True, result=found)
    return out


def cmd_tag(store, names):
    if len(names) == 1:
        emit(_lookup_one_tag(store, names[0]))
    else:
        emit({"count": len(names), "results": [_lookup_one_tag(store, n) for n in names]})


def cmd_suggest(store, name, limit):
    lookup, artist_only, _ = resolve_token(store, name)
    emit({"query": name, "exact": store.describe(lookup, artist_only),
          "suggestions": store.candidates(lookup, limit, artist_only, cutoff=0.6)})


def cmd_zh(store, keyword, limit):
    keyword = keyword.strip()
    if store.ff is not None:
        escaped = keyword.lower().replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")
        rows = store.ff.execute(
            "select name, category, cn_name, post_count from tags "
            "where name like ? escape '\\' or cn_name like ? escape '\\' "
            "order by case when name = ? or cn_name = ? then 0 "
            "when name like ? escape '\\' or cn_name like ? escape '\\' then 1 else 2 end, "
            "post_count desc, name asc limit ?",
            (f"%{escaped}%", f"%{escaped}%", keyword.lower(), keyword, f"{escaped}%", f"{escaped}%",
             max(1, min(limit, 100)))).fetchall()
        results = []
        for name, category, cn_name, posts in rows:
            item = {"tag": display(name), "danbooru": name,
                    "category": CATEGORY_NAMES.get(category, str(category)), "posts": posts,
                    "zh": store.chinese(name) or cn_name}
            results.append(item)
        emit({"query": keyword, "source": "dictionary", "results": results})
        return
    rows = store.cat.execute(
        "select z.tag, z.zh_cn, t.category, t.post_count from zh_translations z "
        "left join tags t on t.name = z.tag where z.zh_cn like ? "
        "order by coalesce(t.post_count, 0) desc limit ?",
        (f"%{keyword}%", max(1, min(limit, 100)))).fetchall()
    emit({"query": keyword, "source": "zh_translations",
          "note": "中文词库未安装，仅查软件自带的少量兜底释义；可在软件设置中下载中文词库",
          "results": [{"tag": display(t), "danbooru": t, "zh": zh,
                       "category": (CATEGORY_NAMES.get(c, str(c)) if c is not None
                                    else "novelai" if store.nai_kind(t) else "unknown"),
                       "posts": p} for t, zh, c, p in rows]})


def related_query(store, query, limit):
    if store.co is None:
        return {"query": query, "ok": False, "error": "cooccurrence_not_installed",
                "hint": "共现数据包未安装，可在软件设置中下载"}
    inputs = []
    for part in query.split(","):
        key = db_key(part)
        if key and key not in inputs:
            inputs.append(key)
    if not inputs:
        return {"query": query, "ok": False, "error": "invalid_query"}
    scores = {}
    cat_cache = {}
    for tag in inputs:
        rows = store.co.execute(
            "select target.name, edge.count from tags source join edges edge on edge.source_tag_id = source.id "
            "join tags target on target.id = edge.target_tag_id where source.name = ? collate nocase "
            "order by edge.count desc, edge.target_tag_id asc limit 50", (tag,)).fetchall()
        base = store.posts(tag) or 1000
        for name, count in rows:
            name = name.lower()
            if name in inputs:
                continue
            if name not in cat_cache:
                cat_cache[name] = store.catalog_row(name)
            cat_row = cat_cache[name]
            other = (cat_row[2] if cat_row else None) or 1000
            union = base + other - count
            jaccard = count / union if union > 0 else 0.0
            total, cooc, matches = scores.get(name, (0.0, 0, 0))
            scores[name] = (total + jaccard, cooc + count, matches + 1)
    ranked = []
    for name, (total, cooc, matches) in scores.items():
        score = min((total / matches) * (1 + (matches - 1) * 0.2), 1.0)
        ranked.append((score, name, cooc))
    ranked.sort(key=lambda item: (-item[0], item[1]))
    results = []
    for score, name, cooc in ranked[:limit]:
        item = {"tag": display(name), "danbooru": name, "score": round(score, 4), "cooccurrence": cooc}
        cat_row = cat_cache.get(name)
        if cat_row is not None:
            item["category"] = CATEGORY_NAMES.get(cat_row[1], str(cat_row[1]))
            item["posts"] = cat_row[2]
        zh = store.chinese(name)
        if zh:
            item["zh"] = zh
        results.append(item)
    return {"query": query, "ok": True, "inputs": inputs, "results": results}


def cmd_related(store, query, limit):
    emit(related_query(store, query, limit))


def descriptive_phrase(token, key, found):
    """Treat unindexed determiner-led descriptions as natural language."""
    if PANEL_CONTEXT_RE.search(token):
        return True
    if found is not None:
        return False
    words = key.split()
    if PHRASE_RE.search(token) and VERB_RE.search(token):
        return True
    if DESCRIPTION_RE.search(token) and len(words) >= 3:
        return True
    if CONTEXT_RE.search(token) or VERB_RE.search(token):
        return True
    if len(words) >= 4 and (FUNCTION_WORDS.intersection(words)
                            or any(w.endswith("ing") and len(w) > 5 for w in words[1:])):
        return True
    return len(words) >= 3 and any(word in DESCRIPTIVE_WORDS for word in words)


def lint_tokens(store, text):
    """Split prompt parts for validation; keep whole |-segments that are themselves tags."""
    tokens = []
    for token in split_prompt(text):
        for part in token.split("|"):
            part = part.strip()
            if not part:
                continue
            lookup, artist_only, _ = resolve_token(store, part)
            if store.describe(lookup, artist_only) is not None:
                tokens.append(part)
                continue
            for sentence in SENTENCE_RE.split(part):
                cleaned = sentence.strip()
                if cleaned and re.search(r"[A-Za-z0-9]", cleaned):
                    if cleaned.endswith((".", "?")):
                        cleaned = cleaned.rstrip(".?").strip()
                    elif cleaned.endswith("!") and " " in cleaned and cleaned[:1].isupper():
                        cleaned = cleaned.rstrip("!").strip()
                if not cleaned:
                    continue
                # 句末多出的孤立标点（如 ". ."）不是标签；`...` 这类词库条目在上面已整段命中。
                if not re.search(r"[^\W_]", cleaned) and store.describe(cleaned) is None:
                    continue
                tokens.append(cleaned)
    return tokens


def stripped_labels(text):
    return [match.group(0).strip() for match in FIELD_LABEL_RE.finditer(text)]


def syntax_warnings(text):
    warnings = []
    body = strip_text_literals(text)
    marks = weight_marks(body)
    for index, (start, end, kind) in enumerate(marks):
        if kind == "glued":
            opener = max((s for s, _, k in marks[:index] if k == "open"), default=start)
            warnings.append({"type": "digit_before_close", "text": body[opener:end].strip(),
                             "note": "数字直接接在 :: 前，NAI 会把这串数字读成新的权重；改为 `…数字, ::`"})
        elif kind == "open":
            following = marks[index + 1] if index + 1 < len(marks) else None
            if following is None or following[2] == "open":
                limit = following[0] if following else len(body)
                lines = body[end:limit].strip().splitlines()
                where = "一直作用到下一个权重开头" if following else "一直作用到串尾"
                warnings.append({"type": "unclosed_weight",
                                 "text": (body[start:end] + (lines[0] if lines else ""))[:40],
                                 "note": f"权重块没有用 :: 闭合，会{where}"})
    stripped = WEIGHT_MARK_RE.sub(" ", body)
    for match in LEGACY_WEIGHT_RE.finditer(stripped):
        warnings.append({"type": "legacy_weight", "text": match.group(0),
                         "note": "旧式 {} / [] / (tag:1.2) 权重，交付前改成 1.2::tag:: 数字权重"})
    for match in TEXT_NO_COLON_RE.finditer(text):
        warnings.append({"type": "text_no_colon", "text": match.group(0)[:40],
                         "note": "无冒号 Text\"文案\" 在 V5/Launcher 中无法关闭自动提取，会导致引号台词被重复收集两遍；请仅保留载体句内单次双引号，或在最末尾改用官方 `Text: 文案`"})
    # Check unclosed ||A|B|| Prompt Randomizer markers (excluding \||/ emoticon).
    rand_body = body.replace("\\||/", "")
    if len(re.findall(r"\|\|", rand_body)) % 2 == 1:
        warnings.append({"type": "unclosed_randomizer", "text": "||",
                         "note": "Randomizer 语法 ||A|B|| 出现奇数个 ||，请成对闭合"})
    return warnings


def nl_estimate(text):
    """Rough natural-language share: words in sentences with a predicate vs. tag words."""
    body = strip_text_literals(text)
    body = re.sub(r"[-+]?\d+(?:\.\d+)?::|::", " ", body)
    nl_words = tag_words = 0
    for chunk in re.split(r"[,\n|]", body):
        for sentence in SENTENCE_RE.split(chunk):
            words = WORD_RE.findall(sentence)
            if not words:
                continue
            if len(words) >= 4 and VERB_RE.search(sentence):
                nl_words += len(words)
            else:
                tag_words += len(words)
    total = nl_words + tag_words
    return {"nl_words": nl_words, "tag_words": tag_words,
            "ratio": round(nl_words / total, 2) if total else 0.0,
            "method": "按英文空白分词；4 词以上且含谓语的句子计为自然语言，其余计为标签词；不计 Text 字面量与权重数字。仅作粗估"}


def cmd_lint(store, text, suggest_limit, compact=False, with_related=None):
    tokens = []
    seen = set()
    for token in lint_tokens(store, text):
        key = norm(token)
        if key and key not in seen:
            seen.add(key)
            tokens.append(token)
    results = []
    counts = dict.fromkeys(("ok", "alias", "nai", "rare", "unknown", "artist_trap", "phrase"), 0)
    for token in tokens:
        lookup, artist_only, warning = resolve_token(store, token)
        key = norm(lookup)
        found = store.describe(lookup, artist_only) if key else None
        if len(key.split()) > 6 or len(key) > 80 or descriptive_phrase(lookup, key, found):
            leading = LEADING_FUNCTION_RE.match(key)
            close = []
            if leading and len(key.split()) <= 3 and found is None:
                close = [c for c in store.candidates(lookup, suggest_limit, cutoff=0.85)
                         if c.get("similarity", 0) >= 0.85]
            if close:
                results.append({"tag": token, "status": "unknown", "suggestions": close,
                                "note": "像是拼错的标签而非自然语言"})
                counts["unknown"] += 1
            else:
                results.append({"tag": token, "status": "phrase", "note": "自然语言片段，不做词库校验"})
                counts["phrase"] += 1
            continue
        if found is None:
            item = {"tag": token, "status": "unknown",
                    "suggestions": store.candidates(lookup, suggest_limit, artist_only, cutoff=0.6)}
        elif found["source"] == "nai":
            item = dict(found, tag=token, status="nai")
        elif not artist_only and found.get("category") in ("artist", "artist(e621)"):
            target = found.get("danbooru") or found.get("tag")
            via = f"经别名命中画师标签 {found['canonical']}" if found["source"] == "alias" else f"命中画师标签 {found['tag']}"
            note = (f"未加 artist: 却{via}；若本意是颜色/画法/普通概念请立即改写为对应规范词或自然语言，"
                    f"确指该画师请显式写 artist:{target}")
            item = dict(found, tag=token, status="artist_trap", note=note)
        elif found["source"] == "alias":
            written, canonical = set(norm(lookup).split()), set(found["canonical"].split())
            if canonical < written:
                dropped = " ".join(w for w in norm(lookup).split() if w not in canonical)
                note = (f"规范名 {found['canonical']} 丢掉了“{dropped}”；需要这层意思时拆成独立 tag"
                        f"（先查 {dropped} 的写法）或保留原写法作描述")
            else:
                note = f"写的是别名，建议改为规范名 {found['canonical']}"
            item = dict(found, tag=token, status="alias", note=note)
        elif norm(lookup) in NAI_RENAMED:
            renamed = NAI_RENAMED[norm(lookup)]
            item = dict(found, tag=token, status="alias", canonical=renamed,
                        note=f"NovelAI 官方要求把 {norm(lookup)} 写成 {renamed}")
        else:
            item = dict(found, tag=token, status="ok")
            weak = found["source"] == "catalog-e621" or (found.get("posts") or 0) < RARE_POSTS
            if weak:
                better = [c for c in store.candidates(lookup, suggest_limit, artist_only, cutoff=RARE_SIMILARITY)
                          if c.get("similarity", 0) >= RARE_SIMILARITY
                          and (c.get("posts") or 0) >= 20 * max(found.get("posts") or 1, 1)]
                if better:
                    item.update(status="rare", suggestions=better,
                                note="只在 e621 或低热度条目中命中，存在更常见的 Danbooru 近似词，可能是拼写错误")
        if warning:
            item["warning"] = warning
        counts[item["status"]] += 1
        results.append(item)

    labels = stripped_labels(text)
    warns = syntax_warnings(text)
    nl = nl_estimate(text)

    rel_map = None
    if with_related:
        rel_map = {}
        for part in with_related.split(","):
            term = part.strip()
            if term and term not in rel_map:
                rel_out = related_query(store, term, 6)
                rel_map[term] = rel_out.get("results", rel_out)

    if compact:
        attention = []
        low_post_ok = []
        ok_nai = []
        ok_tags = []
        for item in results:
            st = item["status"]
            if st == "phrase":
                continue
            if st in ("alias", "rare", "unknown", "artist_trap") or "warning" in item:
                attention.append(item)
            elif st == "nai":
                if item.get("kind") in ("quality", "aesthetic", "year", "rating"):
                    attention.append(item)
                else:
                    ok_nai.append(item["tag"])
            else:
                if item.get("source") != "catalog" or (item.get("posts") or 0) < 3000:
                    low_post_ok.append({"tag": item["tag"], "danbooru": item["danbooru"],
                                        "category": item["category"], "posts": item.get("posts"),
                                        "source": item.get("source")})
                else:
                    ok_tags.append(item["tag"])
        payload = {"total": len(tokens), **counts, "warnings": warns}
        if labels:
            payload["stripped_labels"] = labels
        payload["nl_estimate"] = {"nl_words": nl["nl_words"], "tag_words": nl["tag_words"], "ratio": nl["ratio"]}
        payload["attention"] = attention
        if low_post_ok:
            payload["low_post_ok"] = low_post_ok
        if ok_nai:
            payload["ok_nai"] = ok_nai
        payload["ok_tags"] = ok_tags
        if rel_map is not None:
            payload["related"] = rel_map
        emit(payload)
        return

    payload = {"total": len(tokens), **counts, "warnings": warns}
    if labels:
        payload["stripped_labels"] = labels
    payload["nl_estimate"] = nl
    payload["results"] = results
    if rel_map is not None:
        payload["related"] = rel_map
    emit(payload)


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=("meta", "tag", "suggest", "zh", "related", "lint"))
    parser.add_argument("query", nargs="*")
    parser.add_argument("--file", help="lint: read the prompt from a UTF-8 text file")
    parser.add_argument("--stdin", action="store_true", help="lint: read the prompt from standard input")
    parser.add_argument("--compact", action="store_true",
                        help="lint: summarize normal high-post tags and expand only actionable items")
    parser.add_argument("--with-related", dest="with_related",
                        help="lint: comma-separated suspect tags to fetch top co-occurrences for")
    parser.add_argument("--limit", type=int, default=None)
    parser.add_argument("--data-dir", help="NAI Launcher data directory")
    args = parser.parse_args()

    if args.command == "tag":
        names = [p.strip() for raw in args.query for p in raw.split(",") if p.strip()]
        if not names and (args.stdin or not sys.stdin.isatty()):
            names = [p.strip() for p in sys.stdin.read().lstrip("\ufeff").split(",") if p.strip()]
        if not names:
            parser.error("tag requires at least one tag name")
        store = Store(args.data_dir)
        cmd_tag(store, names)
        return

    joined_query = " ".join(args.query).strip()
    if args.command == "lint":
        if args.file:
            text = Path(args.file).read_text(encoding="utf-8-sig")
        elif args.stdin:
            text = sys.stdin.read().lstrip("\ufeff")
        elif len(args.query) == 1 and joined_query.startswith("@"):
            text = Path(joined_query[1:]).read_text(encoding="utf-8-sig")
        elif joined_query:
            text = joined_query
        elif not sys.stdin.isatty():
            text = sys.stdin.read().lstrip("\ufeff")
        else:
            text = ""
    else:
        text = joined_query

    if args.command != "meta" and not text:
        parser.error(f"{args.command} requires a query")
    store = Store(args.data_dir)
    if args.command == "meta":
        cmd_meta(store)
    elif args.command == "suggest":
        cmd_suggest(store, text, args.limit or 8)
    elif args.command == "zh":
        cmd_zh(store, text, args.limit or 20)
    elif args.command == "related":
        cmd_related(store, text, args.limit or 10)
    else:
        cmd_lint(store, text, args.limit or 3, compact=args.compact, with_related=args.with_related)


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    try:
        main()
    except DataError as error:
        emit(error.payload)
        sys.exit(2)
    except sqlite3.Error as error:
        emit({"ok": False, "error": "database_unavailable", "detail": str(error),
              "hint": "软件正在更新词库或文件被占用，稍后重试"})
        sys.exit(2)
    except (OSError, ValueError, KeyError) as error:
        print(f"tag_lookup: {error}", file=sys.stderr)
        sys.exit(1)
