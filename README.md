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
