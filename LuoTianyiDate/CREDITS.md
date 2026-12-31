# 借物表 / Credits (`LuoTianyiDate`)

本场景仅用于 **UnicornEngine 实时渲染引擎技术演示（非商业用途）**。

## 角色与模型
- **角色版权**：洛天依 © 上海禾念
- **原模型制作**：Nanoda、Kinsama（洛天依 V4 公式服 ver3.3）
- **舞台服设计参考**：苏安Lily（流光协奏）
- **改模与绑定**：FYF714（模之屋：[YOgiGWpyWxmv](https://www.aplaybox.com/details/model/YOgiGWpyWxmv)）
- 请遵守 [《Vsinger 同人创作规约》](https://vsinger.com/aboutus#版权说明) 及原模型随附规约：未经版权方许可不得用于任何盈利途径，模型任一部件仅可用于“洛天依”形象。

## 经典音乐与 MMD 舞蹈序列（均经骨骼/脚部 IK 严格审计，可通过「动画序列」面板下拉切换）
全部骨骼动画均由 `scripts/tools/import_vmd_to_gltf.py` 从公开 `.vmd` 动作数据解析转换（含 `--audit-only` 骨骼与表情预检、三次贝塞尔曲线采样、MMD 单轴膝盖 CCD-IK、防扭曲前臂分摊与头发/裙摆二阶弹簧物理）：
1. **《极乐净土 / Gokuraku Jodo》**（`ClipIndex 0`，`218.50s`）
   - 歌曲：【GARNiDELiA】極楽浄土（[`sm28709142`](https://www.nicovideo.jp/watch/sm28709142)）
   - 动作：**yurie**（[`sm29180863`](https://www.nicovideo.jp/watch/sm29180863)），来源包 `v-idol/vidol-dance-gokuraku`
   - 骨骼匹配：`49/50`（核心 `16/16`，`両目` 544 键，表情 Morph `7/7` 已匹配）
2. **《Lamb.》**（`ClipIndex 1`，`238.10s`）
   - 歌曲：GARNiDELiA《Lamb.》
   - 动作：**yurie**（[`sm22498017`](https://www.nicovideo.jp/watch/sm22498017)），来源包 `Nankawa-Chie/lite3d-remake`
   - 骨骼匹配：`49/49`（**0 缺失**，核心 `16/16`，`両目` 443 键，表情 Morph `7/11` 已匹配）
3. **《霜雪千年》**（`ClipIndex 2`，`241.30s`）
   - 动作：**兰若_Ruo**，镜头：**鬼瞳**，口型：**Viero月城**，表情：`p1` **Sano_** / `p2` **微冷の世界**（使用 **P2** 轨道及随附兰若音源）
   - 来源：模之屋（[`hoxWSTyVuuvp`](https://www.aplaybox.com/details/motion/hoxWSTyVuuvp)）
   - 骨骼匹配：`51/51`（**0 缺失**，Direct-FK 腿部直通 + 单轴膝盖约束 + 平滑贴地防穿模，`手捩` 前臂防扭曲分摊，`両目` 409 键，表情 Morph `8/8` 已匹配）
4. **《广寒宫》**（`ClipIndex 3`，`212.95s`）
   - 动作：**平未央** 拼接完整版（`广寒宫改8`），来源：模之屋（[`3QTmeZX4yBZw`](https://www.aplaybox.com/details/motion/3QTmeZX4yBZw)）
   - 骨骼匹配：`53/53`（**0 缺失**，Direct-FK 腿部直通 + 单轴膝盖约束 + 平滑贴地防穿模，`両目` 572 键，表情 Morph `9/10` 已匹配）
   - 音源：`Assets/BGM_GuangHanGong.mp3`（丸子呦《广寒宫》原唱完整版，来源 Bilibili [`BV1sB2zYVEGo`](https://www.bilibili.com/video/BV1sB2zYVEGo)，`212.95s`；注：原动作包未随附音源，拼接动作长度 `226.87s`，尾段多出 ~13.9s，已按音频时钟严格对齐 `212.95s` 循环播放）
5. **《桃源恋歌》**（`ClipIndex 4`，`234.10s`）
   - 歌曲：GARNiDELiA《桃源恋歌》（[`sm31219241`](https://www.nicovideo.jp/watch/sm31219241)），原舞：みうめ・メイリア・217（[`sm31218942`](https://www.nicovideo.jp/watch/sm31218942)）
   - 动作：**づなうじ** 改善版 · 足IK旋转0化（[`sm31522487`](https://www.nicovideo.jp/watch/sm31522487)），来源：模之屋（[`bMWgZ85ezbSE`](https://www.aplaybox.com/details/motion/bMWgZ85ezbSE)）
   - 骨骼匹配：`51/51`（**0 缺失**，核心 `16/16`，`IK med=8.08mm`，`両目` 752 键，表情 Morph `6/6` 已匹配）
   - 音源：`Assets/BGM_TogenRenka.mp3`（GARNiDELiA 官方上传原舞音源 [`BV1fx411e7Dr`](https://www.bilibili.com/video/BV1fx411e7Dr) / `sm31218942`，`234.12s`；实测起音 `2.10s`，与作者 readme 标注第 62 帧 `2.067s` 精准吻合，无需额外静音填充）
6. **《花月成双》**（`ClipIndex 5`，`199.86s`）
   - 动作：**泠鸢yousa、朽木素、兰若_Ruo**，表情/扇子：**AHKちゃん**，镜头：**GRE**，扇子模型：零式舞扇，编舞：**白小白**（[`BV1nU4y1Y7V4`](https://www.bilibili.com/video/BV1nU4y1Y7V4)），来源：模之屋（[`YczzKzDJBWbK`](https://www.aplaybox.com/details/motion/YczzKzDJBWbK)）
   - 骨骼匹配：`70/70`（**0 缺失**，Direct-FK 腿部直通 + 单轴膝盖约束 + 平滑贴地防穿模，`両目` 405 键，表情 Morph `6/7` 已匹配）
   - 音源：`Assets/BGM_HuaYueChengShuang.mp3`（随附音源：泠鸢、朽木素、魂喵喵翻唱版；作词：夏安兰，作曲：LS，原唱：三无Marblue，`199.86s`）
7. **《千里邀月》**（`ClipIndex 6`，`163.03s`）
   - 动作：**兰若_Ruo**，表情：**Sano_**，口型：**鬼瞳**，镜头：**予沉**（[`av92429713`](https://www.bilibili.com/video/av92429713)），来源：模之屋（[`jM2vx8dbS6Fd`](https://www.aplaybox.com/details/motion/jM2vx8dbS6Fd)）
   - 骨骼匹配：`50/50`（**0 缺失**，Direct-FK 腿部直通 + 单轴膝盖约束 + 平滑贴地防穿模，`両目` 505 键，表情 Morph `9/10` 已匹配）
   - 音源：`Assets/BGM_QianLiYaoYue.mp3`（随附兰若音源，裁去尾段 `5.2s` 静音后对齐 `163.03s`）
8. **《牵丝戏》**（`ClipIndex 7`，`239.44s`）
   - 动作配布：**帅气凌人的我**，来源：模之屋（[`DsufpABTuTGB`](https://www.aplaybox.com/details/motion/DsufpABTuTGB)）
   - 骨骼匹配：核心 **`16/16`**（缺失 12 项均为零权重 `*先` 末端辅助骨），**`IK med=0.64mm`**，表情 Morph `8/8` 已匹配
   - 音源：`Assets/BGM_QianSiXi.mp3`（随附音源：银临、Aki阿杰《牵丝戏》，`239.44s`）

> 注：UnicornEngine 当前实时驱动骨骼（含眼球 `両目/左目/右目` 视线跟踪），GPU 顶点 MorphTarget / BlendShape 面部表情蒙皮尚未接入运行时，因此角色面部保持默认精致状态不产生畸变。

## 场景环境
- 洛天依星光演唱会场馆（`Assets/LuoTianyiConcertStage.gltf`）及程序化 PBR / LED 自发光贴图由 `scripts/tools/generate_concert_stage.py` 原创生成。
