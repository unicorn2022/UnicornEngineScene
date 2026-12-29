# 借物表 / Credits (`LuoTianyiDate`)

本场景仅用于 **UnicornEngine 实时渲染引擎技术演示（非商业用途）**。

## 角色与模型
- **角色版权**：洛天依 © 上海禾念
- **原模型制作**：Nanoda、Kinsama（洛天依 V4 公式服 ver3.3）
- **舞台服设计参考**：苏安Lily（流光协奏）
- **改模与绑定**：FYF714（模之屋：[YOgiGWpyWxmv](https://www.aplaybox.com/details/model/YOgiGWpyWxmv)）
- 请遵守 [《Vsinger 同人创作规约》](https://vsinger.com/aboutus#版权说明) 及原模型随附规约：未经版权方许可不得用于任何盈利途径，模型任一部件仅可用于“洛天依”形象。

## 音乐与 MMD 舞蹈序列（均可通过编辑器「动画序列」面板下拉切换）
全部骨骼动画均由 `scripts/tools/import_vmd_to_gltf.py` 从公开 `.vmd` 动作数据解析转换（含三次贝塞尔曲线采样、MMD 单轴膝盖 CCD-IK、防扭曲前臂分摊与头发/裙摆二阶弹簧物理）：
1. **《极乐净土 / Gokuraku Jodo》**（`ClipIndex 0`，`218.50s`）
   - 歌曲：【GARNiDELiA】極楽浄土（[`sm28709142`](https://www.nicovideo.jp/watch/sm28709142)）
   - 动作：**yurie**（[`sm29180863`](https://www.nicovideo.jp/watch/sm29180863)），来源包 `v-idol/vidol-dance-gokuraku`
2. **《叮叮当当》乘风2023**（`ClipIndex 1`，`35.40s`）
   - 歌曲：《叮叮当当》乘风2023 一公演出（`BV1E24y1K7rj`）
   - 动作：**mars_official**，来源包 `v-idol/vidol-dance-dingdingdangdhang`
3. **《开心摇 / Happy Shake》**（`ClipIndex 2`，`90.50s` 循环）
   - 动作与音频：**妮谷丹**（`BV19N411n7gG`），来源包 `v-idol/vidol-dance-sample`
4. **《Last Surprise (✰Taku Takahashi Remix)》**（`ClipIndex 3`，`209.70s`）
   - 歌曲：Atlus《女神异闻录 5》星夜热舞插曲
   - 动作转化：**Seto** / 原始动画 Atlus，来源包 `v-idol/vidol-dance-last-surprise`

## 场景环境
- 洛天依星光演唱会场馆（`Assets/LuoTianyiConcertStage.gltf`）及程序化 PBR / LED 自发光贴图由 `scripts/tools/generate_concert_stage.py` 原创生成，包含弧形主 LED 大屏、侧翼 LED 屏、三层霓虹光环拱门、桁架灯光矩阵、线阵列音响与天依蓝应援棒海洋。
