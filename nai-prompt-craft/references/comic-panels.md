# 漫画分镜、逐格镜头与跨页连续性

本专题用于单页漫画、四格、多格条带与连续多页漫画。基础语法、出字、UC 冲突清理和灰阶转换仍遵循 `syntax-and-fields.md` 与 `style-and-reverse.md`。

---

## 一、三段式主串结构

漫画主串按 **页面规格 → 逐格镜头 → 角色连续设定** 三段语义组织（用空行分段，不引入 Anima 的 `BREAK`，也不用 `|` 切分这三段；对白出字默认在对应画格载体句中用单次双引号 `"文案"` 触发 V5 自动提取，仅多气泡中文乱序排错时改用主串最末尾空行 `Text: 文案` 手动语法，**切勿重复追加无冒号 `Text"文案",`**，详见 `syntax-and-fields.md`）：

1. **页面规格**：总人数（**按本页不同身份去重**，同一人出场 4 格仍写 `1girl`，多格不写 `solo`）、总格数、排列方式（区分“横长格竖向堆叠”与“左右并排”）、阅读顺序（默认左→右、上→下）、相对面积（如“上浅下大”）、边框/留白与整体画法。无对白的页不自动加气泡或拟声词。
2. **逐格镜头**：按阅读顺序逐格写清格名、景别机位、出场者、当前可见服装与关键状态、动作变化与新状态、文字气泡及局部效果。
3. **角色连续设定**：逐人收束稳定身份、识别锚点与本页服饰状态沿革（补充说明，不能替代逐格状态清单，也不得用无条件设定覆盖格内已发生的变化）。

> **重要提醒**：画漫画/多视图时，必须在 `补充:` 提醒用户：① **V5** 将官网 UC 预设设为 **Light 或 None**（避开 Heavy / Human Focus / Furry Focus 中隐藏的 `multiple views`、`comic`、`halftone`、`screentone`；若用 **V4.5** 则必须设为 **None**，因 V4.5 的 Light 仍含 `multiple views`）；② V5 若需调自定义 UC 须确认 **Effort 处于 High 档**；③ 任一格有字就提醒**关闭官网 Quality Tags 开关**（且 V4.5 原生仅稳英文）。

---

## 二、画格命名、框数规则与 V5 自由画布定位

### 1. 位置化格名（全页唯一、前后统一）
- 用**页面位置 + 大小**命名画格，例如 `the top-left panel`、`the shallow upper panel`、`the narrow middle-left panel`、`the huge bottom panel`。
- 主串和每个角色框必须用**完全一致的格名**，不用模糊的“第 3 格”当格名。布局句先给总格数，再说明行组（`tiers` 是横向行组不是格数）；独立叙事的插格计入总数，不让总格数前后矛盾。

### 2. 一格开几个角色框？
`Character 1:`、`Character 2:` 是**界面输入框容器编号**（每页从 1 重起，不等于人数），每个框**首词固定为 `girl` / `boy` / `other`，紧接一致格名（如 `in the upper panel`）**，按每格可识别主体决定框数：
- **1 名可识别人物** → 1 个框（`girl/boy/other, <一致格名>,` + 该格景别 + 当前可见服装与关键状态 + 动作表情）。
- **同格 2 名以上可识别人物** → 每人 1 个框，**共用完全相同的格名**；每框只详写自己，用方位和接触句提对方，同格共享背景只在一个框里写清，其余框只保留必要空间锚点。
- **匿名局部互动（如只有两只手相握、手抓对方袖口，看不到完整主体）** → **合并为 1 个框**写清双方的入画方向、袖口与接触关系；拆成两框极易被画成两个窄画格！
- **纯道具 / 空镜格** → 按需开 1 个框（`other, <一致格名>, ...`），不展开人物设定。
- **无框前景覆盖**（人物叠在多个底层格上方）：**不增加底层格数与人数**；主串说明底层格数 + 一句覆盖跨度（如 `An unframed foreground overlay occupies the lower center, spanning both bottom panels.`），覆盖人物单开一框以 `girl/boy/other` + 覆盖位置和景别开头。普通局部越框（手/衣角伸出本格边线）仍属本格，不跨进下一格执行新动作。
- **框数上限与合并策略**：V5 最多支持 **22 个角色框**，V4.5 及 Aaalice NAI Launcher 纯文本 `|` 粘贴语法最多 **6 个角色框**；若整页出场人次接近上限，优先将无复杂互动的远景配角或纯道具格并入主串描述，或拆分为两页。

### 3. V5 自由画布分格定位（漫画默认附注）
V5 的 Character Positions 支持**自由画布**且上限 22 个框，对分格精准度提升极大。漫画完整导出默认在 `补充:` 给出一行逐框摆放建议（无需用 V4.5 旧 5×5 网格码）：
- 示例：“角色位置：切 Custom → 点 Character Positions 打开画布，按画格摆放：Character 1 左上、Character 2 右上、Character 3 左下、Character 4 右下（同格双人放在该格内按站位分左右）。”

---

## 三、严格跨页续接与逐格状态纪律

连载漫画默认执行**严格续接**（除非用户明确要求跳时、换装或复用旧版式，明确例外直接遵从）：

1. **先回读上页末格**：逐项核对台词与主人、姿势朝向、每件已知衣物的穿/脱与放置位置、关键道具与场景物件状态（不把失败图的错误悄悄写成剧情，不重复印出旧对白）。
2. **首格完整继承并直接续拍**：本页第 1 格原样延续上页末格的完整服装、道具与状态作为基准（可以是下一瞬间或推拉镜头），不用“同上/延续上页”偷懒，也不在格间跳过变化。
3. **每格写清可见状态，完整衣橱留续接备忘**：跨页全套穿脱沿革保存在续接备忘与第 3 段连续设定中；单格提示词显式写清**当前镜头可见的服装与状态**（被面部特写画框完全裁出画外的鞋袜不必硬塞进特写格以免撑大景别，也不编造未知的隐藏衣物）；未变化可见部分**逐字复用同一描述**；空手/状态空缺用简短当前态表达（如 `her empty left hand`），不列举不存在的物品；新动作不重置另一只手已持有的物件。
4. **变化落在明确一格且瞬间自洽**：在哪一格变化，就在那一格写清动作、接触与新终态（例如“刚把蓝伞靠上门内伞架，右手指尖离开伞柄停在旁边；伞靠在架上，双手空着”——绝不同时写“手握伞”又“手空着”），其后各格逐字沿用新状态。
5. **跨页变换版式与镜头**：每页常规安排 **2–6 格**，下一页必须调整格子布局/面积占比与景别视角组合，避免连续多页套同一套格子模板（固定规格四格 `4koma` 条漫保持四格框架不变，仅在格内轮换景别、机位与构图重心）。

---

## 四、动作线索、隐藏揭示与对白气泡

### 1. 动作线索（按需选用，静态格可全不用）
- **定格形变**：握点、压痕、弯折、衣摆拖尾——最自然稳妥。
- **残影 `afterimage`**：旧轮廓只留在**已经经过**的路径后方，不画在未到达的前方，不误生成多余肢体或新角色。
- **速度线 `speed lines` / 运动线 `motion lines`**：写清起止方向与作用对象（平移与弧线不同）。
- **运动模糊 `motion blur`**：明确只模糊局部肢体或跟拍背景，保住脸和支撑点清晰。
- **接触放射线**：从实际撞击/拍击接触点向外展开。

### 2. 隐藏、揭示与误导机制
- 同一道具在不同格的不同状态（如上格糖头藏在嘴里只露白色棒杆、下格拔出露出红白旋纹糖头）必须**严格隔离在对应格的描述与角色框中**，绝不把两个阶段同时写进跨格全局或同一个角色框。
- 写清误导视觉的真实物理来源（如蒸汽来自同伴的面碗并飘过棒棒糖后方，明确不是香烟或嘴里冒烟；不要在 UC 笼统排除 `steam` 破坏桥段）。
- 故意裁眼、手掌遮半脸、局部 Q 版表现都只绑定到对应画格，不被全局“完整正脸”抹掉，也不把单个格的 Q 版扩散成全页 Q 版。

### 3. 对白、旁白、静默格与后期排字
- **就近单次引号绑定**：每句文案在所属格内明确说话者/思想者、气泡类型（`speech bubble`、`thought bubble`、`narration box` 旁白框、或便签/招牌等道具载体）与双维位置保护区（避开脸与核心道具），直接在载体句中用双引号 `"文案"` 写出逐字原文（保留中文标点、破折号、省略号）；**不要在末尾再重复写无冒号 `Text"文案",`**（会触发 Launcher/V5 双重提取重复印字）。仅当同页多句中文气泡出现吞字或顺序错乱时，改用官方手动模式：删掉句内原文引号（仅留气泡载体位置描述），在 Base Prompt **最末尾**空行追加 `Text: 第一句\n\n第二句`（不加末尾逗号）。
- **静默格省略文字指令**：无对白的格直接不写文字项，不逐格写“本格无字”（仅实图串字时再定向补）。
- **用户要求后期排字时**：生成串只写留出的 `empty speech bubbles`，不写原文进句内引号或末尾 `Text:` 块，原文另列清单交付，且页面按无字处理。

---

## 五、精简范例：三横条并列限色（动作差异 + 边界隔离）

展示三条等高横格竖向堆叠、黑白底 + 每格单强调色、严禁跨格越界的结构（实际交付时补齐角色身份与完整服装）：

Base Prompt:
```text
3girls, comic, screentones, speed lines, emphasis lines, spot color, limited palette,
1.3::Three equal horizontal panels stacked vertically from top to bottom, separated by thin black gutters, each wide letterbox panel framing one face from brow to chin with one hand raised::,
Black-and-white ink rendering across the whole page, with one separate accent color strictly limited to each panel, none of the hands, sparks, ink splatter, or colors cross any gutter,

In the top panel, the girl with a black ponytail is seen straight-on with a slight head tilt, half-closed eyes, and a faint confident smile, looking at viewer, her own right hand raised beside her cheek with thumb and middle finger pressed together right before a finger snap, a single spark flaring at the fingertips, only her eyes, the spark, ink splatter, and speed lines are red while everything else stays grayscale,

In the middle panel, the girl with long white hair is seen in a three-quarter view with narrowed eyes and a serious expression, looking at viewer, her own left index finger hooking the upper edge of a face mask and pulling it down to her chin, revealing her firm closed mouth, only her eyes, the lowered mask, ink splatter, and speed lines are blue while everything else stays grayscale,

In the bottom panel, the girl with a side braid is seen from a low angle with an intense stare, her own right hand thrusting toward the camera with palm open and fingers spread, covering half her face while one wide eye peeks between her fingers, only her eyes, ink splatter, and speed lines are yellow while everything else stays grayscale,

Three distinct girls appear one per panel: black ponytail in the top panel, long white hair in the middle panel, and side braid in the bottom panel, each keeping her own gesture and accent color inside her panel,
```

（若需每格独立精控，可另开 `Character 1:`、`Character 2:`、`Character 3:` 分别对应上、中、下三格，并在 `补充:` 提醒 V5 Custom 画布按上/中/下摆放、UC 预设换 Light 或 None（V4.5 换 None）。）
