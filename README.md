# NAI5 写串大师 (`nai-prompt-craft`)

<p align="center">
  <strong>简体中文</strong> | <a href="README.en.md">English</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Version-v3.4.2-blue" alt="Version v3.4.2">
  <img src="https://img.shields.io/badge/Target-NovelAI%20Diffusion%20V5%20%2F%20V4.5-purple" alt="NovelAI V5 / V4.5">
  <img src="https://img.shields.io/badge/Standard-Agent%20Skills-green" alt="Agent Skills">
  <img src="https://img.shields.io/badge/Launcher-Aaalice%20NAI%20Launcher-orange" alt="Aaalice NAI Launcher">
  <img src="https://img.shields.io/badge/Python-Stdlib%20Only-lightgrey" alt="Python Stdlib Only">
</p>

一套面向 **NovelAI Diffusion V5**（兼容 **V4.5**）的专业 Agent Skill，用于**插画导演式构图推演、提示词撰写、人物位置与大小精控、多人与漫画分镜、参考图反推及出图排错**。按“瘦核心 + 9 个正交参考模块”渐进式披露组织，同时内置 **39,498 条离线法典检索快照** 与 **Aaalice NAI Launcher 本地词库校验工具链**（纯 Python 标准库，零外部依赖）。

---

## 核心亮点

- **三入口路由 + 关键分叉早问 + 两阶段“导演模式”硬停顿**
  - **点子先给画面 + 换批换挡发散**：仅求主题灵感时先给 1–2 句能直接定格看见的单帧画面（不提前填构图参数表；换批时主动切换画面成立方式或情绪频道，单幅叙事/搞笑严守**单帧自足**）；主题已定但构图未定时进阶段一，输出 2–3 套差异化缩略图方案并**强制停顿等你选定**；阶段二再定色并编译交付。
  - **先认已定/已委托，待定分叉合并早问**：用户已明确或已委托自决的选择直接沿用；会改变主体、动作、构图或原画风归属的待定分叉看清全图后合并一次提问，确认前不空转跑全套流程。
  - **快车道直出 & 精确局改 / 反推模式**：已定构图跳过停顿直接交付；改旧稿严守授权范围外逐字符不动（范围外校验问题只提示不擅改）。
- **意图按需两层编译 + NAI 五条默认惯性自检 + 强先验三重解绑协议**
  - 画论术语只用于中文推演；进英文串先锚定经词库核验的 Danbooru 强骨架 Tag，再用自然语言补空间关系、接触受力与几何机制——**且按当前意图按需启用，凡与核心视觉目标冲突的默认件（如纯平/图底融合时的立体光源、媒介割裂时的统一环境光）必须主动留空不写**。
  - 不强行划分“常规/抽象”题材，编译前统一对照 **NAI 5 条顽固默认惯性**（抢镜居中与转身直视 / 双向立体光影与影棚自动补光 / 商业精修统一 / 填满修补 / 3D 实体化与异质抽象构成退化为日常活体）做机械化减法、负权精准剥离、Quality Tags / UC 预设 / **V5 `Effort (High / Medium)`** 开关分流，并引入**低频核心机制单块高权放行红线（`1.8–4.0`）**与 **NAI 分流版「强先验三重解绑协议」**（禁词库外散文否定如 `no halo` / `rather than ...`，保留 `no shoes` / `no headwear` 等词库原生规范词）。
  - 结合实时词库贴数与共现（`tag` / `related` / `suggest`）动态排雷，内置实查 Danbooru 伪义毒词与语境错位速查表（区分全场景伪义雷 `2d`/`fuchsia`/`crop`/`nostalgic`/`headshot` 与语境错位雷 `multiple views`/`refraction`/`reaching out`/`collage`/`triangle`）。
- **实测验证的主体位置与大小精控 + 无人空景尺度锚定**
  - 按**相机光学可读度与主角配比**（而非机械量画高百分比，自然豁免卧姿/蹲姿近景与常规中景群像）解决远景与巨构容器内嵌小人物一加 OC 穿搭就暴涨的两难：
    1. 环境或巨构主导的小比例人物**删 `full body`**（大风景用 `1.3–1.4::very wide shot, distant, scenery::`，巨物内嵌用 `wide shot` + 容器主导句；近大远小纵深图则仅在远景框删 `full body`）；
    2. **保留需缩小的角色框守住 V5 自由画布 `Custom` 控位**（`no humans` 画面中的非人主体/物件需精确定位时同样支持开 `other, ...` 框），卸除框内拉近镜头的 `>1.0` 正权重并将外观整体收进 `0.65–0.75::...::`；
    3. 按光学可读度剥离不可辨微距五官词与被遮挡鞋袜词；常规场景支持**同深度水平对位句**，无人空景/纯静物内置**防英雄道具膨胀三法**（建筑模数尺 + 日常物件比对 + 单向斜影骨架）；
    4. 进阶无缝衔接 **色块草图 + Img2Img** 与 **远景底图 + Inpaint 局部重绘换 OC** 两步分治流。
- **9 维构图两级调度 + 影视与东方美学实体翻译**
  - **4 项必选底盘**（画幅与空间体系、景别与裁切张力、机位/观察者身份/视线、明暗块面调性）+ **1–2 项按需特色抓手**，防 AI 退化成“9 格填表机器”。
  - 内置空间呼吸三法则（视线/运动/头部空间）、影视净/脏单人与深度/三角调度、中国传统三远法与边角/一河两岸/折枝/藏露章法的 NAI 具象英文翻译表。
- **三种色彩策略 & 叙事级反默认偏置**
  - 按题材分流：受限色域（减法控色，规避彩图误用 `monochrome` 抽成黑白）、高饱和多色碰撞（整体多色词 + 硬轮廓/明暗块面压阵）、抽象构成主义。
  - 主动反训练集惯性（`-1::looking at viewer::`、`no humans`、`-1::simple background::`），支持原生 Prompt Randomizer `||A|B|C||` 批量试构图。
- **漫画分镜、源码级原生出字与灵活局部保色灰阶**
  - 三段式主串（页面规格 → 逐格镜头 → 角色连续设定）、位置化格名、匿名双手合框、无框前景覆盖与 V5 自由画布逐框建议；
  - 对齐官网与 Launcher `NovelAiAutoText` 源码的 **V5 双模式精准出字**（默认载体句内单次双引号 `"文案"` 自动提取，多段排错走最末尾空行 `Text: 文案` 手动块，根治无冒号 `Text"..."` 双重提取重复印字；精确区分 V4.5 仅英文与 `None` UC 差异）；
  - 支持任意指定对象局部保色（`spot color`）及仅发+眼保色的半黑白/纯黑白精准明度替换表。
- **清晰的创作护栏与用户主权**
  - **正向质量 / 评分 / 元信息 / 年代词由用户手动管理**（不自动补 `masterpiece` 等，有字必提醒关官网 Quality Tags 开关）；
  - **统一数字双冒号权重** `1.2::xxx::`（数字结尾闭合前必加逗号 `, ::` 防爆图），按需输出精简规范 UC 候选并自动剔除冲突项；
  - **参考图反推铁律**：正面绝不带原画师名，原画风未选先问再交最终稿；单图修改绝不跨图污染。
- **独家双引擎工具链（按需离线法典 + 单轮紧凑词库校验）**
  - 自带 39,498 条离线法典快照（`scripts/site_reference.py`），按需检索 13 本法典、构图与画风教程；
  - 直连 Aaalice NAI Launcher 本地 Danbooru/e621/中文/共现数据库（`scripts/tag_lookup.py` 或内置助手 `search_tags`），支持 `--stdin --compact` 免临时文件单轮紧凑校验、自动拦截裸词撞画师陷阱（`artist_trap`）、按需 `--with-related` 共现排雷、多词批量 `tag` 查询与语法检查。

---

## 目录结构

```text
.
├── README.md                          # 中文说明（放在技能目录外，不影响打包白名单）
├── README.en.md                       # English README
└── nai-prompt-craft/                  # 可直接安装或打包的完整 Skill 目录
    ├── SKILL.md                       # 总控入口：三入口路由、两层编译、硬规则与按需路由
    ├── agents/
    │   └── openai.yaml                # Agent 元数据配置
    ├── references/                    # 9 个职责正交的按需参考模块
    │   ├── syntax-and-fields.md       # 权重红线、五条惯性自检、单/多人字段、反偏置 UC、Randomizer、出字、局改
    │   ├── position-and-size.md       # 人物位置与大小精控（抗细节引力四件套、画布、Img2Img/Inpaint）
    │   ├── composition-and-craft.md   # 9 维两级调度、影视/东方构图翻译、版权/OC、服装与镜面机制
    │   ├── style-and-reverse.md       # 三种色彩模式、反推铁律与结构机制灰区、高危毒词/共现污染表、黑白转换
    │   ├── comic-panels.md            # 漫画三段式主串、跨页严格续接、气泡与分格限色
    │   ├── params-and-versions.md     # V5 Full / Curated / V4.5 容量、功能词、参数与旧语法迁移
    │   ├── troubleshooting.md         # 外科手术 Debug、20+ 高频症状速查与交付核对清单
    │   ├── examples.md                # 8 套全部通过词库 lint 的实战范例
    │   └── tools-and-sources.md       # 13 本离线法典、词库校验与打包说明
    ├── scripts/
    │   ├── site_reference.py          # 离线法典检索引擎（纯标准库）
    │   ├── tag_lookup.py              # Launcher 本地词库校验、反查、共现与语法 lint
    │   └── package_skill.py           # Aaalice NAI Launcher 兼容打包器与导出预检
    └── assets/
        ├── site-reference.parts.json  # 离线法典校验索引
        └── site-reference.zip.part*   # 4 MiB 分块离线快照（运行时内存自动校验合并）
```

---

## 安装与使用

### 方式一：Aaalice NAI Launcher 导入（推荐）

1. 从本仓库 **Releases** 下载最新的 `nai-prompt-craft-v3.4.2-aaalice.zip`（或克隆仓库后按下方命令自行打包）。
2. 打开 [Aaalice NAI Launcher](https://github.com/Aaalice233/Aaalice_NAI_Launcher)，在技能管理中直接导入该 ZIP 压缩包即可（升级时替换旧版，避免同时启用多套同类规则）。
3. 在内置助手中会自动调用 `search_tags` 完成词库核对。

### 方式二：Claude Code / Codex / Cursor / Antigravity 等 Agent 客户端

将仓库中的 `nai-prompt-craft/` 整个文件夹复制到客户端对应的 Skills 目录（保持 `skills/nai-prompt-craft/SKILL.md` 结构，连同 `references/`、`scripts/`、`assets/` 一并保留）。

- 本机若安装并启动过 Aaalice NAI Launcher，`scripts/tag_lookup.py` 会自动定位其只读词库；也可通过环境变量 `NAI_LAUNCHER_DATA` 或 `--data-dir` 手动指定数据目录。
- 未安装 Launcher 时仍可完整使用全部写词、构图与离线法典检索功能（助手会如实注明未做词库校验）。

### 方式三：修改后自行重新打包

在 `nai-prompt-craft/` 目录下运行（Python 3.10+，无需安装第三方包）：

```bash
python -X utf8 scripts/package_skill.py
```

脚本会自动执行版本号校验、允许清单检查、纯 LF 行尾检查、PrivateDataGuard 同口径绝对路径/凭据预检与 ZIP CRC 校验，并在技能目录旁生成 `nai-prompt-craft-vX.Y.Z-aaalice.zip`。

> **注意**：`README.md` 与 `README.en.md` 应保留在 `nai-prompt-craft/` 目录之外（即仓库根目录），避免触发 `package_skill.py` 的白名单拦截。

---

## 对话触发示例

- **完整创作模式（两阶段先挑构图再出词）**
  > “帮我画一个放学后在天台看夕阳的少女，先给我 3 套不同情绪和视角的构图方案。”
- **快车道直出**
  > “直接给串：大远景晾被单草地，人物压在中偏右下约 1/3 高度，抱枕头闭眼，保留我的 OC 穿搭但别把人放大。”
- **参考图反推**
  > “帮我反推这张图的 NAI V5 提示词，不要原画师。”（助手会先询问是否保留原画风，确认后再交最终稿）
- **外科手术式 Debug**
  > “上次那张图构图和光影都对了，只是人物总是直盯镜头而且发色偏灰，只改这两处，其他别动。”

---

## 附带命令行工具速查

在 `nai-prompt-craft/` 目录下可直接运行：

```bash
# 离线法典检索（动作 / 服装 / 构图 / 明确需要时的画师参考）
python -X utf8 scripts/site_reference.py summary
python -X utf8 scripts/site_reference.py search "滑冰" --book raven_composition
python -X utf8 scripts/site_reference.py search --book raven_composition --id raven_composition-3062 --full
python -X utf8 scripts/site_reference.py audit

# 本地 Launcher 词库单轮紧凑校验与反查
python -X utf8 scripts/tag_lookup.py meta
python -X utf8 scripts/tag_lookup.py lint --stdin --compact --with-related "blending" < draft.txt
python -X utf8 scripts/tag_lookup.py zh "过膝袜"
python -X utf8 scripts/tag_lookup.py tag "thighhighs, blending"
python -X utf8 scripts/tag_lookup.py related "school uniform, pleated skirt"
```

---

## 版本演进摘要

- **`v3.4.2`**：完成真实会话日志耗时复盘与工程/创作双轨提效——① **`tag_lookup.py` 排雷修复与单轮管道升级**：修复裸写词（未加 `artist:`）直接或经别名撞上画师词条时误标 `ok` 或诱导改成画师名的漏洞（如 `fuchsia`、`2d → nidy`，现统一拦截为 `artist_trap`）；将已剔除的 `Base Prompt:` 等合法栏名拆入独立 `stripped_labels`，避免混入 `warnings` 引发反复改稿；新增 `--stdin`、`--compact` 与按需 `--with-related` 单轮紧凑校验及多词批量 `tag`，消除反复创建/编辑/删除临时草稿文件与重复查词往返；② **执行顺序与按需检索收敛**：先识别用户已指定或已委托自决的选择，将剩余改变主体/动作/构图/画风归属的关键分叉合并早问；主档默认自足直行，按画面实际冲突处理对应惯性与参考章节（不设机械篇数/条数死上限，亦不在多套词库间重复叠查或盲跑慢速识图/常规裁图脚本），整串校验严格只自动修本次授权范围内的词条；③ **点子层单帧画面发散与单帧自足**：求主题时先给 1–2 句可见单帧画面再按选中项展开构图底盘，“换一批”切换画面成立方式或情绪频道，单幅叙事与搞笑严守删去前后文仍一眼成立的单帧自足法则。
- **`v3.4.1`**：用三条底层公理消除刚性数字切线与材质枚举——① **去枚举化的「构成媒介 `X` vs 借形轮廓 `Y`」生成式反转法则**：移除“云/水/火/烟”固定名单，凡构成画面的实际媒介/光效/笔触/离散群 `X` 异于所借形态 `Y` 的日常实体，统一以 `X` 作语法主语、顺 `X` 物理光学本性写边缘层次并动态剥离 `Y` 的冲突默认表皮；② **相机光学可读度取代刚性 `<45%` 身高比例**：统一覆盖大风景远景与巨物/巨构容器（如巨型切割宝石）内嵌小比例人物及立绘带权 OC 串入图投影，同时自然豁免纵向占比小但镜头贴近的横卧/蹲姿近景与常规中景群像；③ **词库语境真值对齐**：明确区分词库原生高频 `no_*` 规范词（如 `no shoes`、`no headwear`）与散文否定句，区分全场景伪义毒词与语境错位词（补入画外三视图 `multiple views` vs 画内晶体/镜面反射 `reflection`、水下共现 `refraction` 与朝向别名 `reaching out`），并将母题物象化扩展至 `time` 等抽象主题防陈腐符号脑补。
- **`v3.4.0`**：完成全库独立红队交叉审计与 Launcher 源码 / 官网文档逐项核验——① **根治出字双重提取 Bug**：经核对 Launcher `novelai_auto_text.dart` 与官方出字规范，废除会导致台词被抽两遍的无冒号 `Text"文案",`，升级为 **V5 载体句内单次双引号自动模式** + **最末尾空行 `Text: 文案` 手动模式**，`tag_lookup.py` 同步支持字面量前置剥离与 `text_no_colon` 预警；② **五条默认惯性实图强化**：补齐**纯流体/云雾生物“材质做语法主语 + 零实体器官词 + 首轮 `-2::feathers, wings, beak, cel shading, flat color, lineart::`”**（混搭构造体豁免）、**暗调夜景防影棚自动补光双向检查**（`-1.2::overexposure::`）及**纯背影/大俯仰角当前景别可见几何证据**；③ **官方新特性与边界校准**：补入 V5 **`Effort (High / Medium)` 档位机制**（Medium 锁 14 步并禁用自定义 UC）、V5 与 V4.5 在中文出字及 `Light` UC 预设上的代际差异、Launcher 纯文本 `|` 粘贴 6 框上限与 `Character N Undesired Content` 角色独立负面；④ **解锁 `no humans` 画面 `other` 框精准控位**、近大远小纵深图远景框独立去 `full body` 降权、任意指定对象局部保色（`spot color`）灰阶转换与全套 8 组实战范例重新过审。
- **`v3.3.0`**：经 NAI V5 交叉核验与排雷后，精炼融入 6 项通用高价值方法论并做 NAI 原生化适配——新增 **NAI 分流版「强先验三重解绑协议」**（防正向写 `no halo` 欲盖弥彰，兼顾自带特征 IP 首轮负权）、**提示词瘦身优先删减顺序**（第一刀砍解释性元话语）、**创作叙事破口与情绪译物理量（防冗余护栏）**、**换画幅重算物理接触链与 NAI 手部防多指红线**、**同深度水平对位句与无人空景防英雄道具膨胀**、**看图反推防幻觉五纪律**（先问脸在不在 / 不确定清单降粒度 / 防误判饱和度与黑度 / 只偷一件 / 闭图反读）、**海报统一结构油墨与防吞字乱码**及**返图五栏收敛法（Keep / Amplify / Quiet / Remove / Add）**；毒词表增补 `nostalgic`（冷门同人游戏版权词）。
- **`v3.2.0`**：从“固定题材套路”升级为**意图按需两层编译 + NAI 五条顽固默认惯性打勾自检**（抢镜居中 / 立体线稿 / 商业精修统一 / 填满修补 / 3D 实体化），通吃图底融合、媒介割裂、平面构成、抽象/超现实及任意中间灰区而不锁死模板；新增**低频核心机制单块高权放行红线（`1.8–4.0`）**、去商业精修感 Quality Tags / UC 开关分流、反推结构级渲染机制灰区与水印剔除，并补齐实查 Danbooru 毒词与共现污染速查表（`2d`、`fuchsia`、`real life insert`、`collage`、`triangle`、`heart`、`crop`）。
- **`v3.1.2`**：纳入三轮实图对照验证的**远景小人物抗细节引力四件套**（远景 `<45%` 删 `full body` + 高权远景骨架 + 保留 `Character 1` 控位但整体降权 `0.65–0.75::...::` + 剥离微距与被遮挡鞋袜词），补入底图 Inpaint 换 OC 两步流与 `wind`/`blowing` 词义避坑，新增实测范例 4。
- **`v3.1.1`**：补齐阶段二**两层强骨架编译门控**与导演承诺逐项核对；全库 257 词实测扫描并清除 `headshot`（爆头）、`deformed`（Q版）、`medium shot`、`vn bg` 等伪词/毒词与媒介别名；`tag_lookup.py` 新增 `unclosed_randomizer` 校验。
- **`v3.1.0`**：新增三入口路由与两阶段导演硬停顿门控、9 维构图两级调度、影视场面调度与东方传统构图具象翻译表、按题材分流的三种色彩模式（含防 `monochrome` 毒标签警示）、叙事级反默认偏置与 Prompt Randomizer `||A|B||` 语法。
- **`v3.0.0`**：大瘦身重构（18 份文档 / 225 KB → 10 份正交模块，剔除开发 QA 矩阵与冗余免责腔）；新增独立 [position-and-size.md](nai-prompt-craft/references/position-and-size.md) 专题；补齐版权/OC 分层、黑白灰阶转换表、UC 冲突自动剔除与 V5 `alpha transparency` 支持。

---

## 参考与致谢

- [NovelAI 官方文档](https://docs.novelai.net/)
- [Aaalice NAI Launcher](https://github.com/Aaalice233/Aaalice_NAI_Launcher)
- [QuickTagCloud 法典公开快照](https://novelai.quicktagcloud.com/)
- 构思与方法论参考：[Miint-Sunny/nai5-prompting](https://github.com/Miint-Sunny/nai5-prompting)、[1756141021/tag-skill](https://github.com/1756141021/tag-skill)、[nevertoday/350-layout-compositions](https://github.com/nevertoday/350-layout-compositions)、[Luxvanyu/prompt-craft](https://github.com/Luxvanyu/prompt-craft)
