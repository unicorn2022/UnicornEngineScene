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
3. **《WAVEFILE》**（`ClipIndex 2`，`95.40s`）
   - 歌曲：ラマーズP / LamazeP《WAVEFILE》（[`sm11938255`](https://www.nicovideo.jp/watch/sm11938255)）
   - 动作：**hino**（[`sm13147122`](https://www.nicovideo.jp/watch/sm13147122)），来源包 Three.js 官方 MMD 示例（`wavefile_v2.vmd`，音频精确前置 `5.333s` 对齐）
   - 骨骼匹配：`60/90`（缺失的 30 根均为初音专属领带/发束/袖口，躯干/四肢/30 指全匹配，`両目` 117 键，表情 Morph `9/10` 已匹配）

> 注：UnicornEngine 当前实时驱动骨骼（含眼球 `両目/左目/右目` 视线跟踪），GPU 顶点 MorphTarget / BlendShape 面部表情蒙皮尚未接入运行时，因此角色面部保持默认精致状态不产生畸变。

## 场景环境
- 洛天依星光演唱会场馆（`Assets/LuoTianyiConcertStage.gltf`）及程序化 PBR / LED 自发光贴图由 `scripts/tools/generate_concert_stage.py` 原创生成。
