# 构图推演、影视/东方调度、角色、服装与创作技法

先在脑中确立一张“一眼看懂在发生什么、第一视觉焦点在哪”的画面，再把视觉元素翻译成 NAI 真正能画出的具象 Tag 与关系句。

---

## 一、画面创作与信息压缩思维

- **一幅画只留一个主重心**：决定第一眼看什么、其余元素如何通过明暗、大小、轮廓或引导线把视线带向它。
- **主题点子先给画面 + 换批切换成立方式**：当用户只说“帮我想个主题/给几个脑洞”时，每案先给 **1–2 句能直接定格看见的画面**，不提前套下方四项构图底盘，等用户挑中主题后再展开构图方案；用户说“换一批”时，真正切换**画面成立的方式或情绪频道**（可在尺度空间错视、媒介材质/画中画越界、生活切片与瞬间反差间主动换挡，无需每批机械凑固定配额）。
- **单帧自足法则（专治多步连续剧）**：单幅插画没有“前一秒/后一秒”的旁白解释权。无论写叙事还是搞笑，删掉前情和后续、遮掉标题只看定格的这一帧，画内同时在场的并置要素仍须能自己把意思或笑点演出来，绝不写必须靠脑补前后因果才成立的连续段子。
- **先找“叙事破口”（比硬凑道具高级）**：一张图立住往往靠一个“不该在那里”或“该在却不在”的细节（两把椅子拉开一把人不在、雨停了伞还举着、饭吃到一半筷子架在碗上），且它往往不在主体身上，而在她周围/手下/身后。先找破口，道具只是破口的结果。
- **把抽象母题与情绪翻译成物理几何量（带 NAI 精简护栏）**：不要把 `time`、`destiny`、`oppressive`、`lonely`、`dramatic atmosphere` 等抽象母题词/情绪空词或解释性元话语（`which makes the picture feel...`）裸塞进英文（否则模型要么空转，要么乱掏时钟齿轮等陈腐符号），改用**画面自身的空间结构、切面折射、光比或物件状态**落地（如压低原本的天花板、留空长椅其余座位、用晶体纵横切面叠映不同瞬间）。**护栏**：绝不为了烘托情绪凭空塞入多余画外道具或啰嗦长段，防止稀释 NAI 骨架 Tag。
- **高密度压缩优于堆砌清单**：优先用自带多层信息的精准词（如 `dappled sunlight` 一词交代阳光+树荫+白天+宁静；`against backlight at dusk, strong rim light, intense shadows` 一句交代时段+光向+光质+对比）。
- **用具体小道具构建“活的空间”**：不要只写笼统的 `european town` 或 `messy room`，用 4–8 个有性格的具体物件（石板路、铁艺长椅、积雪窗台、未收的茶杯）让生活/叙事空间具备呼吸感（极简舞台、纯色剪影或大面积留白构图除外，按意图主动留空）；同时注意**防跨稿同模子**（多套方案或系列图主动轮换非对称骨架与句式节奏）。
- **反差与辨识锚点**：给角色留 1–2 个不可替代的记忆点（标志配饰、反差道具或独特的穿着状态），比堆 10 个笼统美貌词更有识别度。
- **不写“全都看得见”类废话**：想让人看清哪一面，靠**选对机位、转正朝向与安排景别**做到，而不是写 `fully visible`、`all hands visible`。

---

## 二、构图两级调度（阶段一推演纪律，防填表与缝合怪）

构图涵盖 9 个正交维度，但**严禁每张图把 9 个维度全塞满**（会导致权重稀释、镜头打架、沦为填表机器）。在“完整创作模式”阶段一提出 2–3 套缩略图方案时，严格按**叙事视角/情绪重心差异化**来区分方案（不机械套固定老套路，也不强迫所有维度全互斥），并按以下两级调度：

### 第一级：必选底盘（每套方案必须明确 4 项，锁死骨架）
1. **画幅与空间体系**：选定竖（`832×1216`）/ 横（`1216×832`）/ 方（`1024×1024`）/ 宽（`1920×1088`），并明确是 **3D 写实透视**、**2D 平面装饰/几何裁切**、**等距轴测（`isometric`）**、**媒介割裂混搭**还是 **散点/超现实错位空间**（选定非 3D 体系时，阶段二编译须联动 `syntax-and-fields.md` 的五条默认惯性自检，主动跳过冲突的立体光影与统一环境光）。
2. **景别与裁切张力**：决定远近（特写 / 半身 / 七分身 / 全身 / 远景）以及**完整入画 vs 激进裁切**（切头顶 `cropped head`、半张脸、肢体出画 `out of frame`——裁切感是打破“AI 证件照/立绘感”最立竿见影的开关）。
3. **机位、观察者身份与视线朝向**：决定相机高度/倾角（`from above`, `from below`, `dutch angle`，平视直接默认或自然语言说明）、观察者身份（客观第三人称 / 第一人称 `pov` / 过肩遮挡 / 偷窥监控），并明确人物朝向与视线落点（主动打破默认 `looking at viewer`）。
4. **明暗块面调性（Notan / Value Key）**：**先锁光影调性，再进阶段二配色**——明确高调亮白、低调暗影聚光、强剪影（`silhouette`）、图底融合还是扁平无光影，避免先定死黑剪影、后文又硬套明亮波普的自相矛盾。

### 第二级：特色抓手（每套方案只挑 1–2 项做核心记忆点，其余留白）
- **光学焦段与景深**：广角强透视（`foreshortening`, `fisheye`）、浅景深（`depth of field`）、前后全锐（自然语言写清前景与远景同样清晰），或长焦压缩（**不写空泛的 telephoto lens，改写“巨大的远景建筑/月亮紧贴在主体身后”**）。
- **景层调度与实体遮挡**：用具体前景物体（门框、树叶、窗格、雨伞、人群虚化肩背）构成前景遮挡或框中框。
- **尺度对比（Scale Contrast）**：渺小人物 vs 巨型建筑/巨兽/自然奇观的悬殊体量。
- **平面几何骨架与非常规画框**：用道路、河流、栏杆、光束等实体拼出对角/S 形/三角/放射汇聚，或叠加撕裂纸边、邮票、塔罗牌等实体装饰框。
- **空间呼吸与疏密节奏**：大面积负空间留白 vs 满幅溢画，或一处极密配大片极疏。

---

## 三、导演构图词典 → NAI 具象视觉实体翻译表

**隔离原则**：下表左列（画论/影视/传统构图概念）**只用于中文构思与推演**；写英文提示词时，必须翻译为右列 NAI 真正听得懂的具象视觉实体与空间关系，绝不把 `rule of thirds`、`S-curve composition`、`notan` 直接丢进英文串。

### 1. 空间呼吸三法则（让人物构图摆脱呆板居中）

| 构思概念 | 什么时候用 | NAI 具象翻译写法 |
| :--- | :--- | :--- |
| **视线空间（Eye Room）** | 侧脸或望向画外，营造思绪与呼吸感 | `The girl stands on the left third in profile, looking right across the wide empty dusk sky`（望向的一侧留出更大空域；想制造困顿/紧逼感则反过来贴边面壁） |
| **运动空间（Motion Space）** | 奔跑、滑行、飞翔、行进 | `She runs toward the right edge, with wide open street stretching ahead of her and little space behind`（前进方向留白大于后方） |
| **头部空间与破框张力** | 打破立绘感、营造电影特写压迫或亲密 | 压顶/切顶写 `cropped head, tight framing` 或 `the upper frame edge crops the top of her hair`，肢体出框写 `out of frame` |

### 2. 影视场面调度（一秒拉出电影叙事感）

| 调度手法 | 视觉效果 | NAI 具象翻译写法 |
| :--- | :--- | :--- |
| **净单人（Clean Single）** | 主角孤立、纯粹聚焦 | 主体周边清空无关人影，靠大面积环境或单束光源托出主体 |
| **脏单人 / 过肩（Dirty Single / OTS）** | 对话感、窥视感、强烈纵深 | **不写 `over shoulder`（词库里意为“扛在肩上”）**，用自然语言写 `Viewed past the blurred dark shoulder and head of another person at the lower-left foreground edge, focusing sharply on her face beyond` |
| **深度调度（Depth Blocking）** | 多人纵深层次与空间张力 | 结合 `position-and-size.md`：前景大人物偏下 + 中景人物 + 远景小人物偏上，按纵深阶梯排布并配独立景别 |
| **三角调度（Triangular Blocking）** | 三人稳定而有张力的视线/关系闭环 | 一高两低或两近一远构成不等边三角，写清三人之间的视线箭头（如 A 看 B、B 看手中物件、C 从后方注视两人） |
| **多层前景遮挡（Layered Foreground）** | 偷窥、隐蔽、电影层次 | 明确具体前景实体：`Seen through a half-open doorway and dark hanging leaves in the immediate foreground, framing the bright sunlit figure inside` |

### 3. 中国传统构图与东方美学（国风 / 水墨 / 仙侠 / 东方奇幻）

| 传统章法 | 意境与空间特征 | NAI 具象翻译写法 |
| :--- | :--- | :--- |
| **高远法** | 自下仰望危峰巨阁，崇高威严 | `from below, towering cliff and pavilion rising steeply from the bottom toward misty clouds above, a lone traveler standing far below at the base` |
| **深远法** | 从前山高处层层穿透重峦叠谷 | `from above, overlapping dark mountain ridges receding layer by layer into deep foggy valleys, a winding path disappearing between peaks` |
| **平远法** | 低地平线、近岸远渚平推淡入烟岚 | `wide shot, low horizon, calm river stretching across the middle toward faint pale hills fading into soft mist` |
| **边角式（马一角/夏半边）** | 主体与景物压在左下/右下角，大片留白 | `The crooked pine, pavilion, and lone figure occupy only the lower-left corner while the vast upper and right expanse stays untouched ivory paper, negative space` |
| **一河两岸式** | 近岸与远山被留白水面斜向隔开 | `A rocky foreground bank at lower left and faint distant mountains at upper right separated by a wide pale band of blank water, a lone small boat crossing the center` |
| **折枝 / 截景式** | 只露一枝花鸟探入白纸，或只截大物一角 | `A single blossoming plum branch entering diagonally from the right edge against open blank paper` / `Only the massive corner eaves of an ancient temple extend into the upper-left frame` |
| **藏露与计白当黑** | 以雾、帘、枝叶半遮半露，留白即云水光 | 用 `rolling mist partially hiding the lower half of the pagoda`、`bamboo leaves partially veiling her face` 取代全盘托出；提示 UC 删 `negative space, blank page` |

### 4. 海报与平面表现型版式（仅保留 NAI 高成功率范式）

| 版式范式 | NAI 具象组织要点 |
| :--- | :--- |
| **满出血纹样 + 中心开口** | 四边/四角密集铺满并允许边缘大元素被画框裁切 + 中央受控开口保护脸部与标题 + 柔写实人物配扁平印刷纹样对比 |
| **大标题穿插主体背后** | 巨大文字居中置于人物头部/肩部后方，在载体句内用单次双引号绑定原文（详见 `syntax-and-fields.md` 出字规范），并明确声明“仅轻压笔画边缘、每颗字母保留可辨主体”防整字被头遮没；次级装饰区写明干净几何线条或留白防乱码小字 |
| **统一结构油墨与彩底忌灰** | 高密度拼贴/平面海报里，所有细线框、刻度、准星与辅助描边**锁死同一支油墨色**以统一视觉；彩色底面上的辅助字与细线派生自油墨色或纯白，避开易发脏的中性灰 |
| **图底反转 / 强剪影** | 纯平剪影（`silhouette`）配高对比底色与简洁轮廓锚点，不强迫在黑剪影里显出衣纹和瞳色 |
| **多层载体 / 屏中世界** | 明确区分现实空间层、载体表面层（照片/唱片/屏幕内独立机位与噪点）、无阴影平面印刷 UI 层，相机倾斜不自动歪斜印刷层 |

---

## 四、相机、身体、表情与目光分离

把四个独立维度分开控制，避免互相打架：

| 维度 | 核心锚点 Tag | 配套关系句与防冲突铁律 |
| :--- | :--- | :--- |
| **机位高度与水平角** | `from above`, `from below`, `from behind`, `from side`, `three-quarter view`, `straight-on`, `dutch angle`（平视默认不写或自然语言说明） | 上下、左右各最多写 1 个，不混写打架词（`from side` 与 `three-quarter view` 二选一）；**大俯仰角或纯背影须配套当前景别内实际可见的几何证据**（如半身俯拍写见发旋与肩顶、勿跨景别硬写地板；纯背影写见后脑与后背并剥离五官视线词）；**两人并排走未指定机位时默认 `three-quarter view`**，防纯侧面遮挡 |
| **景别** | `extreme close-up`, `close-up`, `portrait`, `upper body`, `cowboy shot`, `full body`, `wide shot`, `very wide shot` | 同一主体只写 1 个主景别；**绝不写伪词 `medium shot`（词库不存在）和毒词 `headshot`（意为爆头）**；**环境或巨构主导的小比例人物不把 `full body` 与 `wide shot`/`very wide shot` 并列**（`full body` 强先验会把人物撑大；卧姿/蹲姿近景按实际镜头距离选景别）；仅常规大占比全身才写 `full body`；`close-up` 不配 `standing` |
| **姿势与重心** | `sitting`, `kneeling`, `squatting`, `leaning forward`, `walking`, `gliding` | 同一人不同时写互斥体位（如 `standing` 与 `walking`/`sitting`）；**风吹只用 `wind`，勿写 `blowing`（Danbooru 意为“嘴吹气”）** |
| **表情与目光** | `smile`, `light smile`, `parted lips`, `light frown`, `pursed lips`, `half-closed eyes`, `looking at viewer`, `looking away`, `looking back`, `looking at another` | **表情落到可见的嘴部与眼部动作**，不写画不出来的抽象词（如 `calm expression`, `focused`）；**闭眼（`closed eyes` / `sleeping`）绝不写视线词和瞳色**；嘴里叼/咬着东西时不写冲突嘴型；吹气写 `pursed lips, blowing` |

**左右参照规范**：画幅左右默认以**观者视角**为准（容易误读时写 `on the viewer's left`）；身体左右手脚以**人物自身**为准（如 `her own right hand`）。区分“站在左侧、身体朝左、眼睛看左”三个不同命题。

---

## 五、决定性瞬间与动作接触支撑

- **定格在“正在发生的一瞬”**：选择最能看懂意图、受力或交接的瞬间（推门停在门缝刚透出光、递伞停在手指刚要碰到伞柄）。一个人同一时刻只做一个动作，不把拿起、转身、跑开全塞进同一幅画。
- **动作五要素顺序**：承重脚/支撑点 → 躯干倾转 → 双手各自任务 → 头部与目光 → 衣摆/发丝/道具的动势延续。同一只手不能同时执行两项任务；**单人拿大道具时写清两手各自落点与承重部位（压在肩上/抵在小臂），不写笼统的“抱着”以防模型多补一只扶手**。
- **手部描写红线（NAI 防多指）**：控制手部靠整体动作/持物 Tag 与 UC（`bad hands, extra digits`）；**中远景小手绝不逐根点名手指，近景也不在正向里硬数五根手指**（正向反复提 `fingers` 反易拉高权重诱发多指畸形）。
- **换画幅必重算物理接触链**：竖图改横图（或横改竖）时，先逐项检查**手够得到什么、脚踩着什么、背靠着什么**——若边缘栏杆/墙体因换画幅远离身体，必须删改旧接触句（改为手搭自身衣带或邻近新支撑），否则模型够不着会强行多长第三只手去抓。
- **用可见结果锁定中间态**：“刚拿起”“正要倒水”容易被画成已完成，改写为可见物理结果（如“水壶嘴仍朝上，尚未有水流倒出”）。
- **群像共享支撑物分组法**：3 人以上构图，先用 1–2 个共享实体（栏杆、通风设备、长桌、台阶）把人分成高低/左右小组，再把每个人绑定到支撑点、接触点或视线目标上。未查明乐器/职位分工时不瞎分配。

---

## 六、版权角色（IP）vs 原创角色（OC）红线

| 角色类型 | 角色栏怎么写 | 核心红线 |
| :--- | :--- | :--- |
| **版权角色（IP）** | `girl/boy/other, 规范名 (作品名)`（全小写英文/罗马音，如 `archetto (arknights)`，作品名拿不准时补在后面）；常规外观直接由规范名触发 | **严禁凭记忆瞎编生僻 IP 外貌**，先查词库确认规范名；常规默认服装不必逐项抄写，但**用户明确指定的服装、配饰、换装或皮肤逐项写入**；拿不准收录时补 2–3 个确证核心外貌词并在 `补充:` 注明 |
| **原创角色（OC）** | `girl/boy/other` + 当前画面可见的外貌锚点一行；服装与配饰另起一行 | **用户给定的可见外观锚点一个都不删**（发色、瞳色、发型、兽耳、角、尾巴、标志饰品；完整设定留在基准备忘中，若用户提供平时画立绘用的带权 OC 串，按当前镜头的**光学可读度与抢镜风险**弹性投射，见下条与 `position-and-size.md`）；OC 名字本身不触发外貌，句子里改用 1 个视觉锚点指代；缺外貌资料时询问或标明自拟可替换项 |

- 闭眼、纯背影、纯剪影或完全遮脸时，不强迫渲染不可见的瞳色、嘴型或内层衣纹（身份设定备忘不等于单张可见渲染指令）。

---

## 七、服装设计、穿着状态与部件一次定义

1. **组织顺序**：主单品与轮廓 → 领型/袖型 → 外层与内层关系 → 腰部与下装 → 腿饰与鞋履 → 材质、图案与工艺 → 标志配件 → 穿着状态。
2. **部件一次定义**：采用 `颜色/材质/形制 + 部件 + with 细节`，颜色紧贴所修饰衣物（`navy jacket, ivory blouse, burgundy ribbon`），不在后文重复同一件衣服；把空泛评价词换成可见材质与工艺（`embroidery`, `lace trim`, `pleated`, `organza`）。
3. **“怎么穿”比“穿什么”更有灵魂**：加 1–2 个穿着状态词立刻让人物活起来——如 `coat on shoulders`（气场）、`sleeves past wrists`（娇小/怕冷）、`sweater around waist`（随意）、`shoe dangle`（慵懒）、`hood down`、`shirt tucked in`。
4. **语义防坑**：
   - 先查词库中文释义再落笔：`loose socks` 是泡泡袜，`single thighhigh` 是只穿一只过膝袜；要“一只拉起一只滑下”用自然语言写状态。
   - 剪裁与透明层级不混用：`dress` / `gown` / `robe` / `kimono` 各有形制；透明层用 `translucent` / `transparent` 并说明哪一层透明；工艺区分 `print` / `embroidery` / `lace` / `frills`。
   - 物理相容：长发配帽兜/高领写清头发在内还是在外；宽长袖与手部持物相容；短外套露腰线、长外套挡内层。
   - 服装排错顺序：归属主体 → 删冲突词 → 复杂关系改句子 → 调顺序 → 最后才小幅加权。
5. **纯服装片段交付边界**：用户明确只要服装片段时，只交一个可复制片段（必要外貌在前、衣物在后），不补人数、姿势、场景、UC 或参数；明确只要衣物时不写角色。

---

## 八、身份/载体计数、镜面几何与超现实机制

### 身份、现场人数、描绘与载体（防乱加框）

| 画面情景 | 身份数 | 现场真人 | 正确写法 |
| :--- | :---: | :---: | :--- |
| 三位同事同房交谈 | 3 | 3 | `3girls`，3 个角色框 |
| 桌上摊着同一人的三张旅行照 | 1 | 0 | 主串交代俯拍桌面与三张照片，说明人只出现在照片里；不写 `3girls` |
| 一人站平面镜旁 | 1 | 1 | `1girl`，主串交代镜内对应反射，**镜像绝不单开角色框** |
| 一人与猫/非人搭档同框 | 2（1人+1物） | 1人+1物 | 主串写 `1girl, cat`（勿写 `solo`）；伴随小宠可写主串，若动物/机甲/核心物件需独立控位或复杂专属动作，单开 `other, ...` 框隔离动作 |
| 同一人在三格漫画连续出场 | 1 | 每格 1 | 主串写 `1girl`，可按每次出场分 3 个角色框隔离动作（见 `comic-panels.md`） |

- **照片/画中画**：载体内部可有独立机位与光照，外层桌面光影与纸边投影留在外层，不把唱片刻像、立牌或玩偶写成额外真人。
- **普通平面镜与多切面晶体折射**：普通平面镜把相机对镜面作对称确认可见范围，有限镜面自然裁切、动作同步；曲面镜、波纹水面或**多棱面宝石/晶体折射出的多重影像均不单开角色框**（主串保持去重身份数如 `1girl` 且不写 `solo`，用 `reflection` 配合切面几何落地，**勿误用专指画外排版三视图/角色设定集的 `multiple views`**）。
- **幻想倒影**：锁死现实主体与倒影的共有结构，用正向状态写明现实侧保持原貌（如 `bare branches`），仅在倒影区域指定变化（如仅水中倒影枝干绽放白花），不在正向写 `no blossoms` 防反向激活。
- **超现实 / 跨层连接四步法**：写出**起点 → 变形/越界接触点 → 传播路径 → 终点与保持正常的边界**（如发丝变发光丝带再化作游鱼、手指推弯漫画边线），切忌同时加全局“禁止重叠/禁止变形”抵消机制。
