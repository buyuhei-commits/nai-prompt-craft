# 实战成稿范例集

以下范例均按 v3.4.1 规范编写并通过本地 Launcher 词库（`tag_lookup.py lint`）实测核验（不含自动质量词、统一数字权重、外貌走角色栏、普通插画每行末尾逗号），用于示范结构与分工，不把范例中的人物、配色或题材带入其他任务。

---

## 例 1：单人高信息量氛围（花滑定格）

展示：关键物件前置 → 姿势/表情/景别/机位/光影 → 承重接触与动势句 → 外貌服装落角色栏。

Base Prompt:
```text
1girl, solo, ice skates,
figure skating, gliding, outstretched arms, light smile, looking to the side, full body, from below, from side, outdoors, dusk, backlighting, rim light,
She balances on her own left skate across an outdoor ice rink with the supporting knee slightly bent while her right leg extends behind her just above the ice, traveling right with more open ice ahead than behind,
1.3::Her left blade touches the ice, leaving a thin curved scratch and a small spray of ice shavings::,
Distant city lamps soften into small amber points across the cool blue twilight ice while a warm overhead rink lamp rims her braid and shoulders,
clean anime linework, softly graded shadows,
```

Character 1:
```text
girl, mature female, grey hair, long hair, single braid, pale skin,
dark blue fitted skating dress with long translucent sleeves, short layered skirt, silver trim, white footwear, ice skates,
```

补充:
- 推荐画幅起点：竖幅 `832×1216`（完整展现全身与滑行冰面）；如需提供负面候选，可手动选用 `lowres, worst quality, bad quality, jpeg artifacts, watermark, signature, cropped legs`（V5 请确认 `Effort: High` 后填写）。
- 词库核验：已通过本地 Launcher 词库（`tag_lookup.py lint`）校验，0 语法警告、0 别名与未知词。

---

## 例 2：双人同景深定距互动（隔桌递地图）

展示：主串统筹场景与简短位置关系，各人外观/服装/专属动作与 `source#`/`target#` 进各自角色栏（从左到右编号），彻底防串味。

Base Prompt:
```text
2girls, map, train interior, table, window,
upper body, sunset, sunlight, soft overhead lamp,
Two adult travelers sit facing each other across a narrow train table at eye level, the woman in the blue coat on the viewer's left passing a cream folded map to the woman in the red scarf on the viewer's right, their hands and map meeting at the clear center of the table,
gentle gouache shading, thin warm-brown linework, muted color,
```

Character 1:
```text
girl, mature female, short hair, black hair, brown eyes,
blue wool coat over a cream sweater,
sitting, holding map, source#giving, right hand extending map forward, left hand resting on lap, light smile, looking down,
```

Character 2:
```text
girl, mature female, long hair, brown hair, green eyes,
green jacket, red scarf,
sitting, leaning forward, target#giving, reaching, both hands reaching toward map, parted lips, looking down,
```

补充:
- 推荐画幅起点：横幅 `1216×832`。
- 角色位置（可选强化）：若左右位置飘动，切 Custom 打开 Character Positions，Character 1 放中左（约 `x:0.28, y:0.55`），Character 2 放中右（约 `x:0.72, y:0.55`）。

---

## 例 3：一近一远“位置 + 大小”精确纵深（前景半身 + 背景远景小人）

展示：画布纵横错位 + 独立景深/景别词 + 主串尺度对比句（不加全局 `very wide shot`），兼控人物在画面中的精确位置与大小占比。

Base Prompt:
```text
2girls, train station platform, depth of field, sunset, warm sunlight, cool shadows,
The woman in the winter coat fills the left foreground from the waist up, while the girl with brown hair stands far down the platform on the upper right, clearly much smaller in the frame,
clean anime linework,
```

Character 1:
```text
girl, mature female, long hair, grey hair, pale skin, blue eyes,
long coat, burgundy knit scarf,
in the foreground, upper body, looking at viewer, light smile,
```

Character 2:
```text
girl, 0.7::brown hair, school uniform, shoulder bag::,
in the background, standing in the distance, from behind, facing away,
```

补充:
- 推荐画幅：横幅 `1216×832`。
- 角色位置（V5 自由画布）：切 `Custom` → 点 `Character Positions`，将 **Character 1** 放在左下（约 `x:0.25, y:0.65`），**Character 2** 放在右上（约 `x:0.76, y:0.40`）。
- 远景 Character 2 删去 `full body` 并对外观整体降权 `0.7::...::`，防止背景小人被拉大；若需严格像素占比，先用色块草图走 **Img2Img（`Strength 0.70` 起试）**。

---

## 例 4：单人远景小人物 + 保留角色框降权控位（抗细节引力实测范式）

展示：大前景环境主导 + 远景小人物（约 1/3 高度）如何**既保留 `Character 1` 守住 V5 `Custom` 位置控制，又不被 OC 穿搭把人物撑大**——删 `full body`、主串高权远景骨架 + 角色框整体 `0.7::...::` 降权 + 剥离微距面部词与被草遮挡的鞋袜。

Base Prompt:
```text
1girl, 1.35::very wide shot, distant, scenery::, standing, hugging object, pillow hug, pillow, head tilt, closed eyes, outdoors, meadow, tall grass, white flower, clothesline, bed sheet, laundry, wind, blurry foreground, depth of field, pine tree, forest, chair, blue sky, orange sky, cloud, sunset, sun, sunlight, backlighting, rim light, sunbeam, lens flare, light particles,
A diagonal clothesline runs from the upper-left foreground far into the right distance, strung with large white bedsheets billowing in the wind, the nearest sheets filling the left edge huge and softly out of focus,
A very small distant girl stands alone in the lower center-right amid tall wild grass that hides her feet, both arms wrapped around a fluffy white pillow with a pale lavender pillow stacked on top, her cheek resting on the pillow,
A simple pale green chair stands alone in the grass on the right, pine trees lining the meadow behind her as the low late-afternoon sun backlights the sheets and casts warm sunbeams beneath a deep blue sky and one pink-orange cloud,
```

Character 1:
```text
girl, 0.7::black hair, medium hair, wavy hair, one side up, yellow scrunchie, petite, blue cardigan, open cardigan, white shirt, brown skirt, long skirt::,
```

补充:
- 推荐画幅：竖幅 `832×1216`。
- 角色位置（V5 自由画布）：保留 `Character 1` 切 `Custom` 打开 Character Positions，锚点放中偏右下（约 `x:0.62, y:0.68`），大前景留白交给左侧床单。
- 关键机制：不写 `full body`、Character 1 绝不加 `>1.0` 权重而整体压到 `0.7`，并剥离被高草遮住的鞋袜与微距眼/痣词；若需在极小尺度上追求高精度发饰穿搭，可先出无 OC 远景底图再仅对小人做 Inpaint 换人。

---

## 例 5：无人水墨留白（构图占比与 UC 避坑）

Base Prompt:
```text
no humans, boat, willow tree, mountain, fog, negative space,
1.4::The crooked willow and small wooden boat occupy only the lower-left quarter while the upper and right areas remain open, calm, untouched ivory paper::,
A faint band of distant mountains emerges through mist along the lower edge, two thin horizontal ink strokes suggest water beneath the boat, and a single small muted red seal stamp mark rests near the bottom-left margin,
ink wash painting, traditional media, limited palette, visible paper fibers,
```

补充:
- 推荐画幅：横幅 `1216×832`。
- **关键设置提醒**：**V5** 请将官网 UC 预设切换为 **Light 或 None**，**V4.5 请切换为 None**（避免隐藏的 `negative space, blank page` 把留白强行填满）；左下角为无字朱印色块，常规保留 `signature` 仅抑制文字签名即可，若实测连红章色块一并抹去可临时从手写 UC 移出 `signature`。

---

## 例 6：双格连续漫画 + 中文出字（单身份跨格与严格状态续接）

Base Prompt:
```text
1girl, comic, 2koma, flower shop, storefront, white gutters, black panel borders,
Two vertically stacked panels read from top to bottom, the upper panel shallow and the lower panel larger, featuring the same florist with a short auburn bob, green apron, and cream shirt in both panels,

In the upper panel, a waist-up view shows the florist wearing her green apron over a cream shirt, lifting the metal shop shutter with both hands as morning sunlight enters beneath it, a small white speech bubble beside her head at upper right reading "早安。",

In the lower panel, a closer upper-body view shows the same florist wearing her green apron over a cream shirt, setting a pot of yellow flowers onto the now-open windowsill with both hands and looking down at the flowers with a gentle smile, the quiet morning street softly visible beyond the glass,

The same adult florist with short auburn bob hair, green apron, and cream shirt appears once in each panel, clean black ink lines and light halftone shading, yellow reserved for the flowers and morning sunlight,
```

Character 1:
```text
girl, in the upper panel, mature female, short hair, auburn hair, bob cut,
green apron over a cream shirt,
lifting metal shutter with both hands, light smile, looking up,
```

Character 2:
```text
girl, in the lower panel, upper body, mature female, short hair, auburn hair, bob cut,
green apron over a cream shirt,
placing a pot of yellow flowers on windowsill with both hands, gentle smile, looking down,
```

补充:
- 推荐画幅：竖幅 `832×1216`。
- **关键设置提醒**：本页含中文对白（仅限 **V5** 原生中文出字；句内单次双引号 `"早安。"` 会自动触发文字提取，**切勿在末尾重复追加无冒号 `Text"早安。"`**），请**关闭官网 Quality Tags 开关**（防止 `no text` 吞字），并将 **V5 UC 预设换为 Light 或 None**（避开 `multiple views, halftone`；若改写英文对白用于 V4.5 则 UC 须设 **None**）。
- 角色位置（V5 自由画布）：切 `Custom` → 打开 Character Positions，Character 1 放上格中央（约 `x:0.50, y:0.25`），Character 2 放下格中央（约 `x:0.50, y:0.70`）。

---

## 例 7：影视脏单人 + 受限色域（冷蓝雨夜与唯一暖黄提灯，反证件照偏置）

展示：前景虚化遮挡（脏单人）+ 视线空间 + 模式 A 受限色域（用 `blue theme, limited palette` 避开 `monochrome` 毒标签，仅把暖黄强调色留给提灯与脸颊反光）+ 反默认 `looking at viewer` 偏置。

Base Prompt:
```text
1girl, rain, lantern, street, wet, night,
holding lantern, upper body, from side, looking away, parted lips, blue theme, limited palette, muted color, moonlight, backlighting, depth of field,
Viewed past the blurred dark silhouette of a rain-streaked shop doorway edge at the lower-left foreground, the girl stands in the right third under cold blue moonlight holding a glowing warm amber lantern, looking left down the empty wet alley with open space stretching ahead of her gaze,
Warm amber light from the lantern illuminates her fingers and casts a soft orange reflection across her cheek while the surrounding street and rain settle into deep muted blue shadows,
painterly, soft shading,
-1::looking at viewer::,
```

Character 1:
```text
girl, mature female, short hair, black hair, wet hair,
blue raincoat, dark navy raincoat, hood down,
```

补充:
- 推荐画幅：横幅 `1216×832`（给左侧视线方向留足呼吸空间）。
- 本例故意用 `blue theme, limited palette` 替代 `monochrome`，保住暖黄提灯焦点不被抽成黑白；并用 `-1::looking at viewer::` 压掉直视镜头惯性。

---

## 例 8：高级机制片段（平面镜局部反射 & 幻想倒影）

**有限平面镜（只写镜内可见部分，不给镜像另开角色框）：**
```text
1girl, solo, mirror, upper body,
Viewed from an oblique eye-level angle, an adult violinist in a navy blazer stands beside a rectangular wall mirror, adjusting her collar with her own right hand,
The mirror reflects the visible portion of the same woman performing the exact same collar-adjusting motion, with the mirror's lower frame cutting off her reflection below the chest,
```

**幻想水面倒影（正向锁定现实原貌，仅指定水中变化）：**
```text
no humans, bare tree, pond, water, reflection, wide shot,
A bare winter tree with leafless dark branches stands on the grassy bank of a still pond,
Below the shoreline, its reflection follows the exact same trunk and branching pattern across the calm water, except white blossoms bloom along the reflected branches in the pond while the real branches above the bank stay bare,
```
