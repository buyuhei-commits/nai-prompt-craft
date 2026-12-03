# 离线法典检索、Launcher 词库校验与打包指南

本技能自带离线法典快照，并直连 Aaalice NAI Launcher 词库做逐词校验（所有脚本仅用 Python 标准库，路径相对技能目录）。

---

## 一、离线法典检索（`scripts/site_reference.py`）

离线快照位于 `assets/site-reference.zip.part*`（共 39,498 条法典条目 + 92 条共创作品 + 教程课件，脚本自动在内存中校验读取，无需手工合并）。

### 13 本离线法典速查

| 法典 ID | 条目数 | 适用查询场景 |
| :--- | ---: | :--- |
| `artist_nai5_personal` | 2,688 | **V5 单画师（2199）与画风组（489）**；用户明确要求画师时优先查 |
| `nai5_community_pack` | 2,105 | V5 全参数实战配方、多角色分区与自然语言案例 |
| `raven_composition` | 3,315 | 27 大类的姿势、动作、互动、表情、服装、背景与构图 |
| `suozhang` | 5,671 | 风格、OC、种族、服装、场景综合词条 |
| `kisegaeningyou` / `qianteng` | 430 / 125 | 更衣人偶 / 千藤衣柜——服装结构与穿搭搭配 |
| `composition_style` | 64 | 叙事构图、镜头与场景句块 |
| `artist_nai45_personal` / `nai45_community_pack` | 5,468 / 6,855 | V4.5 旧代画师与案例（迁移参考，需核对 V5 语法） |
| `jiegou_yuandian` / `enter_codex` | 274 / 321 | 旧代构图调参经验与站长仓库 |
| `suozhang_r18` / `mengshen_r18` | 11,840 / 342 | 成人向分类（仅在明确对应请求时按需检索） |

### 常用检索命令

```powershell
python -X utf8 scripts/site_reference.py summary
python -X utf8 scripts/site_reference.py search "滑冰" --book raven_composition
python -X utf8 scripts/site_reference.py search "coat" --book kisegaeningyou --book qianteng --limit 5
python -X utf8 scripts/site_reference.py search "paper" --book nai5_community_pack --limit 4
python -X utf8 scripts/site_reference.py search "色彩" --kind tutorial --limit 6
python -X utf8 scripts/site_reference.py search --book raven_composition --id raven_composition-3062 --full
python -X utf8 scripts/site_reference.py stats
python -X utf8 scripts/site_reference.py audit
```

- 多词搜索为 **AND** 逻辑，无命中时换词或缩小查询；确认命中后用 `--id ... --full` 读完整备注、角色串和负面，不盲抄标题，也不把例图附带的无关角色或画师直接移植。

---

## 二、NAI 软件词库校验（`scripts/tag_lookup.py` / `search_tags`）

本技能不自带冗余词库，直接只读读取 Aaalice NAI Launcher 安装的数据（Danbooru/e621 合并词库 + 可选 ffdkj 中英词库与共现数据）。数据目录查找顺序：`--data-dir` → 环境变量 `NAI_LAUNCHER_DATA` → Launcher 默认目录。

### 命令与内置助手对照

| 命令行 (`scripts/tag_lookup.py`) | Launcher 内置助手 (`search_tags`) | 用途 |
| :--- | :--- | :--- |
| `lint --file draft.txt` | `mode: "search"` 配 `queries`（每次最多 10 词查词条；权重闭合、数字贴 `::`、出字与栏名结构由助手人工逐项复核） | 交付前整串校验正负面 |
| `tag "thighhighs"` | `mode: "search"` | 查规范名、分类、帖子数与中文释义 |
| `suggest "blury"` | `mode: "search"`（换关键词重查） | 拼错或不确定词找候选 |
| `zh "过膝袜"` | `mode: "translate"` | 中文反查规范英文 Tag |
| `related "school uniform, pleated skirt"` | `mode: "suggest"` | 查共现关联词、找低频概念伴生词并排查共现污染（仅参考，不自动全抄） |
| `meta` | — | 查看本地词库路径与版本 |

> **低频/特殊机制排雷习惯**：写陌生视觉手法、特殊媒介或构图机关词时，除整串 `lint` 外务必配合 `tag`（查看 `category` 防画师标签伪装成颜色/风格词，如 `2d`/`fuchsia`；看 `posts` 判断是否属低频弱信号）与 `related` / `suggest`（发现高价值伴生词如 `blending → no lineart + flat color`，并排雷受污染词如 `collage`/`triangle`）。

### `lint` 返回状态处理原则
- `ok`：词库精确命中（区分 `source: "catalog"` Danbooru 主词条与 `"catalog-e621"` 仅兽迷库词条；写非 furry 常规动漫时留意仅命中 `catalog-e621` 的词在普通日漫域可能偏弱）。
- `alias`：写的是别名，按提示改规范名（如 `thigh highs` → `thighhighs`）；若规范名丢失了额外含义则按提示拆词或改自然语言。
- `nai`：NovelAI 官方专用词（质量/美学/复杂度/数据域/角色类型 `girl`/`boy`/`other` / 透明词 / 改名词如 `peace sign`），按对应约定处理。
- `rare`：仅在 e621 或极低热度命中且存在高热度近似 Danbooru 词，多半是拼写错误（如 `blury` → `blurry`），逐项核对。
- `unknown`：未命中；真实 Tag 按原义核对候选，有意的专名、花名或短自然语言可保留，**不为把报告清零而破坏原意**。
- `phrase`：自然语言片段，跳过逐词校验。
- `warnings`：务必逐条修复——涵盖权重未闭合（`unclosed_weight`）、数字紧贴 `::`（`digit_before_close`）、旧式 `{}`/`[]`/`(x:1.2)`（`legacy_weight`）、Randomizer 语法 `||` 未成对闭合（`unclosed_randomizer`）、无冒号 `Text"..."` 重复提取隐患（`text_no_colon`，应改用句内单次 `"文案"` 或最末尾空行 `Text: 文案`）和栏目标头混入正文提醒（`field_label`）。

---

## 三、Aaalice NAI Launcher 兼容打包（`scripts/package_skill.py`）

修改完技能后，从技能目录运行：

```powershell
python -X utf8 scripts/package_skill.py
```

脚本会自动执行以下预检并在技能目录旁输出 `nai-prompt-craft-vX.Y.Z-aaalice.zip`（可用 `--output` 指定路径）：
1. 校验 `SKILL.md` frontmatter（`name` 规范、`description` 以 `vX.Y.Z` 开头且 ≤ 1024 字符）。
2. 校验允许清单（仅允许 `SKILL.md`、`agents/*.yaml`、`references/*.md`、`scripts/*.py` 与 4 MiB 分块快照）。
3. 按 Launcher PrivateDataGuard 同口径扫描所有文本，**禁止出现本机绝对路径与凭据**，并**拒绝 CRLF 行尾（必须纯 LF）**。
4. 校验快照 SHA-256 与最终 ZIP CRC 完整性。

---

## 四、NovelAI 官方校准文档索引

- 模型与容量：https://docs.novelai.net/en/image/models/
- 多角色与定位：https://docs.novelai.net/en/image/multiplecharacters/
- 权重语法：https://docs.novelai.net/en/image/strengthening-weakening/
- 提示词基础与标签：https://docs.novelai.net/en/image/basics/ · https://docs.novelai.net/en/image/tags/
- 文字渲染：https://docs.novelai.net/en/image/textrendering/
- 质量词与 UC 预设：https://docs.novelai.net/en/image/qualitytags/ · https://docs.novelai.net/en/image/undesiredcontent/
- 局部重绘、采样与精简档：https://docs.novelai.net/en/image/inpaint/ · https://docs.novelai.net/en/image/stepsguidance/ · https://docs.novelai.net/en/image/sampling/ · https://docs.novelai.net/en/image/effort/
