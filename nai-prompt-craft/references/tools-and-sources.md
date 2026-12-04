# 离线法典检索、Launcher 词库校验与打包指南

本技能自带离线法典快照，并直连 Aaalice NAI Launcher 词库做逐词校验（所有脚本仅用 Python 标准库，路径相对技能目录）。

---

## 一、离线法典检索（`scripts/site_reference.py`）

离线快照位于 `assets/site-reference.zip.part*`（共 39,498 条法典条目 + 92 条共创作品 + 教程课件，脚本自动在内存中校验读取，无需手工合并）。**按需调用边界**：仅在用户明确要求查画师配方，或遇到陌生动作、冷门服饰结构、特殊媒介确实需要参考写法时按需检索；常规写串与看图反推不默认翻查法典。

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
| `lint --stdin --compact`（或 `--file draft.txt`） | `mode: "search"` 配 `queries`（每次最多 10 词分批查疑词；权重闭合、数字贴 `::`、出字结构由助手人工复核） | 交付前整串校验正负面（免临时文件，默认折叠高频正常词、展开异常项与 `<3000` 帖低频词贴数） |
| `lint --stdin --compact --with-related "t1, t2"` | `mode: "suggest"` | 整串校验同时仅对指定可疑机制词带出前 6 个共现词排雷 |
| `tag "thighhighs, blending"` | `mode: "search"` | 单个或批量查规范名、分类、帖子数与中文释义 |
| `suggest "blury"` | `mode: "search"`（换关键词重查） | 拼错或不确定词找候选 |
| `zh "过膝袜"` | `mode: "translate"` | 中文反查规范英文 Tag |
| `related "school uniform, pleated skirt"` | `mode: "suggest"` | 查共现关联词（返回分类与贴数，辅助排查共现污染；仅参考，不自动全抄） |
| `meta` | — | 查看本地词库路径与版本 |

> **按需复用与单源排雷原则**：已知规范词义与类别直接复用；若环境同时存在多套词库工具（如宿主机内置 Danbooru 查询、Launcher `search_tags`、命令行 `tag_lookup.py`），用户指定了哪套就优先用哪套（仅在外部工具不检 NAI 语法时补一次 `lint --stdin --compact` 或人工核闭合），不在多套工具间重复查询同一批词。仅对存疑机制词或疑似受污染词（如 `collage`、`triangle`）按需查共现。

### `lint` 返回状态处理原则
- `ok`：非画师类（或已显式加 `artist:`）词库精确命中（区分 `source: "catalog"` Danbooru 主词条与 `"catalog-e621"` 仅兽迷库词条；`--compact` 模式下高频正常词收进 `ok_tags`，`<3000` 帖低频词或非主库词单列于 `low_post_ok` 供核对强度）。
- `artist_trap`：**未加 `artist:` 前缀却直接或经别名命中画师标签**（如裸写 `fuchsia` 命中画师 Fuchsia、裸写 `2d` 经别名命中画师 `nidy`）！严禁误当普通 `ok` 或按别名改成画师名；若本意是颜色/画法/普通概念请立即改写为对应规范词或自然语言，确需指定该画师时必须显式写 `artist:规范名`。
- `alias`：写的是别名，按提示改规范名（如 `thigh highs` → `thighhighs`）；若规范名丢失了额外含义则按提示拆词或改自然语言。
- `nai`：NovelAI 官方专用词（质量/美学/复杂度/数据域/角色类型 `girl`/`boy`/`other` / 透明词 / 改名词如 `peace sign`；`--compact` 下常规类型/功能词归入 `ok_nai`，意外混入的质量/美学/年代/分级词仍保留在 `attention` 提醒）。
- `rare`：仅在 e621 或极低热度命中且存在高热度近似 Danbooru 词，多半是拼写错误（如 `blury` → `blurry`），逐项核对。
- `unknown`：未命中；真实 Tag 按原义核对候选，有意的专名、花名或短自然语言可保留，**不为把报告清零而破坏原意**。
- `phrase`：自然语言片段，跳过逐词校验。
- `stripped_labels`：已自动识别并剔除的 `Base Prompt:`、`Character 1:` 等栏目标头提示（非语法错误，不计入 `warnings`，无需因此反复改稿；实际粘贴进输入框时只取标头后的内容）。
- `warnings`：真正的语法错误，交付前须处理——涵盖权重未闭合（`unclosed_weight`）、数字紧贴 `::`（`digit_before_close`）、旧式 `{}`/`[]`/`(x:1.2)`（`legacy_weight`）、Randomizer 语法 `||` 未成对闭合（`unclosed_randomizer`）和无冒号 `Text"..."` 重复提取隐患（`text_no_colon`，应改用句内单次 `"文案"` 或最末尾空行 `Text: 文案`）。**精确局改保护**：整串校验若发现用户锁定范围外存在别名或旧写法，仅自动修改本次授权范围内的词条，范围外问题提示一次即可。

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
