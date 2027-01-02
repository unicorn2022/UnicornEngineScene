# UnicornEngineScene

UnicornEngine 测试场景资产仓库，采用 **“单场景独立分支 + main 全量汇总分支”** 结构管理：

- **main 分支**：汇总包含全部测试场景，主引擎仓库默认以 Git Submodule 挂载至 Content/Scenes/。
- **场景独立分支**（例如 sponza）：仅包含对应单个场景的 .uscene 场景文件与原始模型贴图，便于按需轻量拉取。

## 目录规范

``text
<SceneName>/
├── <SceneName>.uscene   # 场景描述文件（JSON：节点树、组件参数、相机、动画序列与相对路径）
├── Assets/              # 原始模型与贴图资源
├── Materials/           # （预留）该场景自定义材质 Shader 源码
└── Cache/               # 自动生成的私有缓存（已通过 .gitignore 忽略）
    ├── Assets/          # 模型 .uasset / LOD / Meshlet Cluster 展开缓存
    └── Shaders/         # （预留）自定义材质 Shader 编译缓存
``

## 当前场景

| 场景名 | 独立分支 | 说明 |
| :--- | :--- | :--- |
| Sponza | sponza | Khronos PBR Sponza 经典测试场景（含默认光源、大气云、粒子、公告牌、贴花、半透明、骨骼守卫与蕨类植被） |
| CornellBox | cornell-box | McGuire Archive Cornell Box 经典 GI/颜色溢出/软阴影测试场景（含 Original/Mirror/Sphere/Water 等变体） |
| LuoTianyiDate | luo-tianyi-date | 与洛天依约会的一天（默认展示场景：暮色樱花湖畔咖啡露台 + 高精度「流光协奏」洛天依骨骼模型、《风之子》4 段循环舞蹈序列与 BGM；借物表见 `LuoTianyiDate/CREDITS.md`） |

## 超大型测试场景（百度网盘托管）

以下超大型场景由于体积较大（数百 MB 至数 GB）或包含超出 GitHub 单文件 **100 MB** 限制的资产文件，**不新建 Git 分支、不纳入仓库版本控制**（已在 `.gitignore` 中忽略），统一通过百度网盘分发：

| 场景名 | 目录 | 来源 | 说明 | 百度网盘 |
| :--- | :--- | :--- | :--- | :--- |
| San Miguel | `SanMiguel/` | McGuire Archive | 约 1000 万三角形开放式庭院场景，适合测试几何管线与 Alpha-Test 植被 | [百度网盘](https://pan.baidu.com/s/5QEnZMN-PA0GOIv_HuPu2aw) |
| Lumberyard Bistro (Exterior / Interior) | `Bistro/` | McGuire Archive / NVIDIA ORCA | 室外与室内双场景（约 386 万三角形），适合测试多光源、PBR 与反射 | [百度网盘](https://pan.baidu.com/s/5QEnZMN-PA0GOIv_HuPu2aw) |
| Zero-Day | `ZeroDay/` | NVIDIA ORCA (Beeple) | 暗光 + 霓虹灯高自发光场景，适合测试时域降噪稳定性与体积雾 | [百度网盘](https://pan.baidu.com/s/5QEnZMN-PA0GOIv_HuPu2aw) |
| Intel Sponza | `IntelSponza/` | Intel Graphics Research | 现代 4K PBR 重制版 Sponza（已整合 Base + Colorful Curtains glTF 2.0：`IntelSponza.gltf + IntelSponza.bin`，约 574 万三角形，4K BaseColor + 2K Normal/MR） | [百度网盘](https://pan.baidu.com/s/5QEnZMN-PA0GOIv_HuPu2aw) |

> **使用方式**：从百度网盘下载对应压缩包（如 `Bistro.zip`、`SanMiguel.zip`、`ZeroDay.zip`、`IntelSponza.zip`）放入本仓库根目录（即 `Content/Scenes/`）后，直接双击运行 `UnpackLargeScenes.bat`（或 `python tools/manage_large_scenes.py unpack`）即可自动解压（也支持 `--zip-dir <下载目录>`）。若后续对这四个大场景做了任何改动，必须运行 `PackLargeScenes.bat`（或 `python tools/manage_large_scenes.py pack`）自动重新打包并重新上传至网盘。所有 `*.zip` 均已通过 `.gitignore` 忽略，严禁提交到仓库。
