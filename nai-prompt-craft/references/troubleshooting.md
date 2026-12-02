# 出图排错、定向修订与交付核对

---

## 一、定向修订四原则（防止越改越长、越改越乱）

1. **先要线索再动手**：用户只说“还是不行/不好看”且既无实图也无明确错误描述时，先问一个关键问题（哪里偏了：构图、站位、姿势、外貌还是画风），不盲猜重改。
2. **锁定基线、最小替换**：以当前作品最近认可的版本（或本轮送入的原稿）为基线。只替换出问题的关系或词段，**移除被取代的旧冲突句**，不往原串末尾不断叠加“补丁句”，默认不增加总长度；已画对的姿势、身份和风格保持不动。
3. **单变量对照，先文本后参数**：排查顺序永远是 **提示词冲突/词义 → 角色归属与画布位置 → 关键句块/权重 → 参数与草图控制**。一次只改一类因素，同 seed 观察效果（换模型或采样器时不期待同图）。
4. **两轮止损与换控制方式**：同方向连续两轮有反馈的修订仍无改善时，立刻停止堆词和飙高权重——回退到较好版本，重新检查隐藏开关（Quality Tags / UC preset）或直接切换 **画布草图 Img2Img / Inpaint**（详见 `position-and-size.md`）。

---

## 二、常见症状速查与优先修法

| 实际症状 | 优先排查原因 | 立即可试的修法 |
| :--- | :--- | :--- |
| **整张图变成一片彩色噪点 / 泥浆** | 画师名或 Tag 以数字结尾紧贴 `::`（如 `na_tarapisu153::` 被读成权重 153），或权重未闭合 | 改为 `na_tarapisu153, ::`（数字与 `::` 间加逗号）；补全所有闭合 `::` |
| **彩色图被抽成黑白灰 / 点缀色消失** | 误写了 `monochrome`（如 `monochrome blue background` 触发全局黑白开关） | 删掉 `monochrome`，改用 `blue theme`、`limited palette`、`muted color` 与全局环境光色温 |
| **画面像呆板 AI 证件照 / 立绘** | 默认居中全入画 + 习惯性 `looking at viewer` + 缺少前景遮挡或空间呼吸 | 启用激进裁切（`cropped head` / `out of frame`）、视线/运动空间偏置、脏单人前景遮挡，并用 `looking away` 或 `-1::looking at viewer::` 打破直视镜头 |
| **高饱和多色图脏乱串色** | 手工给十几个物体分别硬塞不同颜色词，导致扩散模型颜色互染 | 叙事图切**模式 A** 用减法压背景杂色；潮流多色图切**模式 B** 改用 `colorful`, `pop art` 等整体词 + `thick outlines`, `high contrast` 稳住轮廓块面 |
| **人物位置没按要求站 / 左右互换** | 角色区仍在 `AI's Choice`；角色框顺序与左右文字或 Custom 坐标矛盾 | 切 `Custom` 打开 Character Positions 摆点；角色框从左到右按 `Character 1`、`Character 2` 排序；删掉与点位冲突的方位词 |
| **人物总是太大、怎么拉都不远** | 主串混写了 `full body`（80 万帖立绘大词碾压 `wide shot`）；角色框内细节密度过高或带 `1.1/1.2` 正权重触发细节引力；留了瞳色/泪痣或被草遮挡的鞋袜词 | **抗细节引力四件套**：① 删 `full body`，主串开头改 **`1.35::very wide shot, distant, scenery::`**；② **保留 `Character 1` 控位**，删所有 `>1.0` 权重并整体降权 **`0.65–0.75::...::`**；③ 剥离微距面部词与被遮挡鞋袜词；④ Custom 拉到目标偏位（仍需像素锁定则走草图 Img2Img 或底图 Inpaint 换 OC） |
| **走完导演推演后，景别/机位变弱或漏掉关键设定** | 阶段二直接把中文散文直译成弱短语，漏了强骨架 Tag（或误写了词库不存在的 `medium shot`）或漏翻冷暖互补色 | 按两层编译先补齐规范骨架 Tag（景别/机位/体位/场景/光向），再用自然语言补空间关系；逐项回核阶段一承诺的画幅、冷暖色与抓手 |
| **两人一近一远拉不出大小差** | 仅靠画布上下摆点，未写景深与各自景别 | 控件上下错位 + 前景框写 `in the foreground, upper body` + 远景框写 `in the background, standing in the distance, full body` + 主串补尺度对比句 |
| **多人特征串色 / 融成一个人** | 把外貌写进了 Base Prompt；两个 Custom 点位离得太近；单人 UC 带了 `extra characters` | 外貌全移入各自角色框；拉开点位间距；UC 删除 `extra characters`；必要时在各自角色 UC 排除对方发色/衣色 |
| **多人动作张冠李戴 / 施受反了** | 把所有动作词全堆在主串前两行；英文句用 `Character 1` 指人 | 把各人专属动作/表情/视线写进各自角色栏第三行并配 `source#` / `target#` / `mutual#`；主串句子改用简短视觉锚点指人（如 `the girl in the red scarf`） |
| **背靠背画成同向坐 / 只转头** | 主串与角色框的躯干朝向、接触点不一致 | 明确写 `back-to-back, upper backs touching, torsos facing opposite directions`，并让左右角色框分别朝左、朝右 |
| **姿势画糊 / 多腿 / 动作僵硬** | 多个互斥姿势词打架，或长句把核心体位写散、同一手分配了多个任务 | 保留 1 个准确姿势 Tag 锚定体位，句子补停顿瞬间、承重支撑与单一手部任务 |
| **袜子 / 服装款式画错** | 误用 Danbooru 词义（如 `loose socks` 实为泡泡袜、`single thighhigh` 是只穿一只） | 用 `tag_lookup.py zh` / `tag` 核对真实词义；不对称穿着状态改用自然语言描述 |
| **机位压不低 / 俯拍变平视** | 缺少视角词或与其他取景要求冲突 | 补 `from below` / `from above`（可试 `1.2::from above::`）并配合可见结果（如“可见伞顶与地面”），避免互斥视角词并列 |
| **画面文字缺失或拼错** | 官网 Quality Tags 开着（隐藏 `no text`）；手写 UC 含 `text`/`logo`；用了 `Text:` 冒号 | 提醒关闭官网 Quality Tags；删 UC 里的 `text` 和 `logo`；句中用双引号绑定载体与双维位置，末尾写 `Text"文案",`（无冒号） |
| **水墨留白被填满 / 网点质感消失** | 官网 UC 预设开了 Heavy / Human Focus（隐藏含 `negative space, blank page, halftone, screentone`） | 提醒将 UC 预设换为 `Light` 或 `None`；删手写 UC 冲突项 |
| **旧相纸 / CRT 画面太干净** | 通用 UC 排除了 `lowres, jpeg artifacts, blurry, scan artifacts, film grain` | 按介质目标撤除对应 UC 项，预设改 `None` |
| **图底融合 / 纯平图形总长出立体阴影、黑描边或杂物** | 误写了光线路径/边缘光；低频机制词（如 `blending`）权重过弱；开了 Heavy UC 或 Standard Quality Tags | 撤掉立体光影词；对核心机制词块开单块高权（`2.0–4.0`）+ 末尾负权剥离（`-1.5::soft shading, cel shading, gradient::` 或仅压 `black outline, dark shadow`）；UC 换 `Light`/`None`，按需降级或关闭 Quality Tags |
| **实拍照片混搭 2D / 粗粝拼贴海报被磨成光滑动漫 CG** | 误写统一环境光与电影调色；Quality Tags 把质感拉滑；Heavy UC 暗杀 `film grain, halftone, blurry`；误用 `2d`/`real life insert` | 分层独立写材质、不写统一打光；关闭或降级 Quality Tags + UC 切 `None`；删 `2d`（画师 `nidy`）与 `real life insert`，实拍底改用 `photo background, real world location, mixed media` |
| **错位借位 / 2D 裁切窗被脑补成 3D 实物，或多点对齐总飘** | 未声明平面印刷/无厚度蒙版；毫米级几何对齐超出纯 T2I 稳态 | 句中写死平面图形/2D 蒙版与精确对齐部位，必要时负权排除真实实物；反复飘移时果断改用底图或平涂色块草图走 `Img2Img` / 局部 `Inpaint` |
| **加了某低频概念词后突然串出无关画风、角色或怪元素** | 踩中伪装成普通词的画师标签或受污染共现词（如 `2d`、`fuchsia`、`collage`、`triangle`、`heart`、`crop`） | 立刻用 `tag_lookup.py tag` 与 `related`（或 `search_tags` `suggest`）核查分类与共现，替换为干净词或自然语言 |
| **角色自带光环在 UC 里去不掉** | 角色标签先验压过普通 UC | 撤掉 UC 同名词，在主串末尾改用正向负权重 `-1::halo::`（必要时 `-2`）+ 可见结果句 `Nothing floats above her head.` |
| **闭眼角色强行睁眼** | 写了 `closed eyes` 又保留了视线词或瞳色 | 删除 `looking at *` 与瞳色词（包括设定里原有的瞳色） |
| **画面过饱和 / 边缘发脆** | Guidance 过高、多处高权重或对比词叠加 | 降低 Guidance 至 `5.0~5.5`；撤掉非核心权重；必要时再试调高 Rescale |
| **大量细节被忽略** | token 接近或超过模型上限，无效修饰词挤占预算 | 先删同义堆叠和未指定装饰，保留核心关系与身份锚点；确认是否误用了 Curated 或 V4.5 |
| **精确像素位置/大小怎么改词都飘** | 纯文本 + 中心锚点无法硬锁矩形像素边界 | 停止反复抽卡，直接走 **Paint New Image 色块草图 + Img2Img（Strength 0.65~0.75）** 或成图后 **Inpaint** |

---

## 三、交付前精简核对清单

交付前快速扫一遍适用项（只在内部自检，不把清单贴进回复）：

- **范围与反推**：未携带无关旧图的删改或负面；反推已排原画师名、水印与作者署名，原画风已获用户选择（若含结构级渲染机制已在询问中说明）。
- **字段与人数**：人数词只在主串最前出现一次；单人无动物按需用 `solo`，多人绝不用 `solo`；角色栏只写不带数字的 `girl`/`boy`/`other`，未把完整外貌两边重复抄；多人时角色框从左到右编号且动作归属清楚。
- **按需编译与 5 条惯性自检**：五类骨架按当前意图按需启用，未给纯平融合/媒介割裂/抽象画面强塞冲突的立体光影或统一色调；已对照 NAI 五条默认惯性（抢镜居中 / 立体线稿 / 商业精修统一 / 填满修补 / 3D 实体化）做减法、负权与开关检查；景别只选 1 个且与可见部位一致；闭眼无视线词和瞳色；纯景补 `no humans`。
- **翻译边界与毒词排雷**：英文串中无残留画论空词（如 `rule of thirds`、`60-30-10`、`notan`、`S-curve`）；已规避已知毒词与共现雷（`monochrome` 彩图误用、`2d`、`fuchsia`、`real life insert`、`collage` 高权、`triangle` 人像高权、`heart`、`crop`、`headshot`、`deformed`、`medium shot`、`vn bg`、`over shoulder`、`blowing`）；阶段一承诺已全部落地无遗漏。
- **位置大小与高权红线**：远景/小人物（<45% 高）已删 `full body`、主串用高权远景骨架，并**保留 `Character 1` 控位但对外观整体降权 `0.65–0.75::...::`**；低频核心机制高权（`1.8–4.0`）仅放行最多 1 块且未滥用于外貌穿搭；依赖毫米级对齐或像素锁定时已提示草图 Img2Img / Inpaint。
- **语法与开关**：权重统一 `1.2::xxx::` 且全部闭合、数字结尾前加逗号 `, ::`；无自动正向 quality/score/meta/year；有字或去商业精修感时已提醒关/降 Quality Tags；大留白/网点/粗纸印刷/漫画已提醒 UC 预设改 `Light`/`None`；多人 UC 已删 `extra characters`。
- **格式与校验**：栏名写在代码块外，块内纯净可直接复制，普通插画每行末尾带逗号；已执行 `tag_lookup.py lint`（低频词辅以 `tag`/`related`）或 `search_tags`（不可用时如实说明未校验）。
