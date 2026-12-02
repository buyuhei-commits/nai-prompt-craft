import argparse
import json
import re
import sys
import zipfile
from pathlib import Path

sys.dont_write_bytecode = True

from site_reference import ARCHIVE, ROOT, audit_archive, digest, snapshot_bytes


MAX_FILE_BYTES = 16 * 1024 * 1024
MAX_TOTAL_BYTES = 50 * 1024 * 1024
MAX_FILES = 500
MAX_PATH_DEPTH = 8
# 4 MiB 分块兼容单文件上限只有 5 MiB 的旧版 Launcher。
PART_BYTES = 4 * 1024 * 1024
MAX_DESCRIPTION = 1024

# 只打包这些文件；其它残留（旧分块、.pending.zip、缓存）直接报错。
ALLOWED = (
    re.compile(r"SKILL\.md"),
    re.compile(r"agents/[\w.-]+\.yaml"),
    re.compile(r"references/[\w.-]+\.md"),
    re.compile(r"scripts/[\w.-]+\.py"),
)
SNAPSHOT_SOURCES = {ARCHIVE.name, ARCHIVE.with_suffix(".parts.json").name}
SNAPSHOT_PART_RE = re.compile(r"site-reference\.zip\.part\d+")
IGNORED_PARTS = {"__pycache__", ".cache"}

# 与 Launcher PrivateDataGuard 相同口径的导出预检；反斜杠一律写成 \x5c，避免扫描到本文件自身。
ABSOLUTE_PATH_PATTERNS = (
    re.compile(r"\bfile:(?://(?:localhost)?/|//[^/\s]+/)[^\s\"'`<>]*", re.I),
    re.compile(r"(?:^|[^A-Za-z0-9])(?:[a-z]:[\x5c/])[^\s\"'`<>]*", re.I | re.M),
    re.compile(r"(?:^|[^A-Za-z0-9])\x5c\x5c[^\x5c/\s]+[\x5c/][^\s\"'`<>]+", re.M),
    re.compile(r"(?:^|[\s\"'`(=\[\]{},])//[^/\s:]+/[^\s\"'`<>]+", re.M),
    re.compile(r"(?:^|[^A-Za-z0-9])/(?:Users|home|root|srv|var|tmp|opt|etc|mnt|media|Volumes|"
               r"workspace|workspaces|usr|bin|sbin|lib|lib64|dev|run|proc|sys|boot|data|storage|"
               r"sdcard)(?:/[^\s\"'`<>]*)?", re.I | re.M),
)
CREDENTIAL_PATTERNS = (
    re.compile(r"-----BEGIN (?:[A-Z0-9 ]+ )?PRIVATE KEY(?: BLOCK)?-----", re.I),
    re.compile(r"\bbearer\s+[A-Za-z0-9._~+/=-]{16,}", re.I),
    re.compile(r"\b(?:api[_-]?key|access[_-]?token|refresh[_-]?token|client[_-]?secret|"
               r"private[_-]?key|password|passwd)\b[\"']?\s*[:=]\s*[\"']?[A-Za-z0-9_+/.=-]{8,}", re.I),
    re.compile(r"\b(?:pst-[A-Za-z0-9_-]{10,}|sk-(?:proj-)?[A-Za-z0-9_-]{20,}|gh[pousr]_[A-Za-z0-9]{20,}|"
               r"github_pat_[A-Za-z0-9_]{20,}|xox[baprs]-[A-Za-z0-9-]{20,}|hf_[A-Za-z0-9]{20,}|"
               r"AKIA[0-9A-Z]{16})\b"),
    re.compile(r"\beyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\b"),
)


def read_front_matter():
    text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not match:
        raise ValueError("SKILL.md is missing YAML front matter")
    fields = {}
    for line in match.group(1).splitlines():
        key, _, value = line.partition(":")
        fields[key.strip()] = value.strip()
    name = fields.get("name", "")
    description = fields.get("description", "")
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) or len(name) > 64:
        raise ValueError(f"Invalid skill name: {name!r}")
    if not description or len(description) > MAX_DESCRIPTION:
        raise ValueError(f"Description must be 1-{MAX_DESCRIPTION} characters")
    version = re.match(r"v(\d+\.\d+\.\d+)", description)
    if not version:
        raise ValueError("Description must start with the version, e.g. v2.7.0")
    return name, version.group(1)


def scan_private_text(relative, content):
    try:
        text = content.decode("utf-8")
    except UnicodeDecodeError:
        return []
    problems = []
    for kind, patterns in (("absolute path", ABSOLUTE_PATH_PATTERNS), ("credential", CREDENTIAL_PATTERNS)):
        for pattern in patterns:
            for match in pattern.finditer(text):
                line = text.count("\n", 0, match.start()) + 1
                problems.append(f"{relative}:{line}: {kind}: {match.group(0).strip()[:60]}")
    return problems


def collect_sources():
    entries, rejected = {}, []
    for source in sorted(ROOT.rglob("*")):
        if source.is_symlink():
            raise ValueError(f"Symbolic links are not supported: {source.name}")
        if not source.is_file():
            continue
        relative = source.relative_to(ROOT)
        if IGNORED_PARTS.intersection(relative.parts) or source.suffix == ".pyc":
            continue
        name = relative.as_posix()
        if relative.parent.as_posix() == "assets" and (
                relative.name in SNAPSHOT_SOURCES or SNAPSHOT_PART_RE.fullmatch(relative.name)):
            continue
        if not any(pattern.fullmatch(name) for pattern in ALLOWED):
            rejected.append(name)
            continue
        entries[name] = source.read_bytes()
    if rejected:
        raise ValueError("Files outside the package allowlist: " + ", ".join(rejected))
    return entries


def package(output=None):
    name, version = read_front_matter()
    if output is None:
        output = ROOT.parent / f"{name}-v{version}-aaalice.zip"
    output = output.resolve()
    if output.is_relative_to(ROOT):
        raise ValueError("Write the import package outside the skill directory")
    audit_archive(ARCHIVE)
    sources = collect_sources()

    problems = []
    for relative, content in sources.items():
        problems += scan_private_text(relative, content)
        if relative.endswith((".md", ".py", ".yaml")) and b"\r\n" in content:
            problems.append(f"{relative}: CRLF line endings")
    if problems:
        raise ValueError("Export pre-check failed:\n  " + "\n  ".join(problems))

    entries = {f"{name}/{relative}": content for relative, content in sources.items()}
    payload = snapshot_bytes()
    index = {"format": 1, "bytes": len(payload), "sha256": digest(payload), "parts": []}
    for offset in range(0, len(payload), PART_BYTES):
        chunk = payload[offset:offset + PART_BYTES]
        part_name = f"{ARCHIVE.name}.part{len(index['parts']) + 1:03d}"
        entries[f"{name}/assets/{part_name}"] = chunk
        index["parts"].append({"name": part_name, "bytes": len(chunk), "sha256": digest(chunk)})
    entries[f"{name}/assets/{ARCHIVE.with_suffix('.parts.json').name}"] = (
        json.dumps(index, ensure_ascii=False, indent=2).encode("utf-8")
    )

    if len(entries) > MAX_FILES or sum(map(len, entries.values())) > MAX_TOTAL_BYTES:
        raise ValueError("Package exceeds the importer's file count or total size limit")
    seen = set()
    for entry_name, content in entries.items():
        segments = entry_name.split("/")
        if len(segments) > MAX_PATH_DEPTH or any(segment in {"", ".", ".."} for segment in segments):
            raise ValueError(f"Unsupported archive path: {entry_name}")
        if entry_name.casefold() in seen:
            raise ValueError(f"Colliding archive path: {entry_name}")
        seen.add(entry_name.casefold())
        if len(content) > MAX_FILE_BYTES:
            raise ValueError(f"Entry exceeds the importer's per-file limit: {entry_name}")

    output.parent.mkdir(parents=True, exist_ok=True)
    temporary = output.with_name(output.name + ".pending")
    try:
        with zipfile.ZipFile(temporary, "w", zipfile.ZIP_DEFLATED,
                             compresslevel=9, allowZip64=False) as archive:
            for entry_name, content in sorted(entries.items()):
                entry = zipfile.ZipInfo(entry_name)
                entry.create_system = 0
                entry.external_attr = 0x20
                entry.compress_type = zipfile.ZIP_DEFLATED
                archive.writestr(entry, content, compresslevel=9)
        if temporary.stat().st_size > MAX_TOTAL_BYTES:
            raise ValueError("Compressed package exceeds the importer's size limit")
        with zipfile.ZipFile(temporary) as archive:
            if archive.testzip() is not None:
                raise ValueError("Package CRC validation failed")
        temporary.replace(output)
    finally:
        if temporary.exists():
            temporary.unlink()
    return {"package": output.name, "version": version, "files": len(entries),
            "bytes": output.stat().st_size, "sha256": digest(output.read_bytes()),
            "largest_entry_bytes": max(map(len, entries.values())),
            "snapshot_parts": len(index["parts"]), "snapshot_sha256": index["sha256"]}


def main():
    parser = argparse.ArgumentParser(description="Package this skill for Aaalice NAI Launcher import.")
    parser.add_argument("--output", type=Path, default=None,
                        help="default: <skill-name>-v<version>-aaalice.zip next to the skill folder")
    args = parser.parse_args()
    print(json.dumps(package(args.output), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, zipfile.BadZipFile) as error:
        print(f"package_skill: {error}", file=sys.stderr)
        sys.exit(1)

# Release fingerprint: NPC-312-4B117F94884DC44E762704DC
