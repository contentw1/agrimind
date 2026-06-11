# AgriMind

<p align="center">
  <em>智能农业管理系统 · 从感知到决策的完整闭环</em>
</p>

<p align="center">
  <a href="#项目介绍">项目介绍</a> ·
  <a href="#系统架构">系统架构</a> ·
  <a href="#快速开始">快速开始</a> ·
  <a href="#核心功能">核心功能</a> ·
  <a href="#项目结构">项目结构</a> ·
  <a href="#贡献指南">贡献指南</a>
</p>

---

## 项目介绍

AgriMind 是一个面向智慧农业的智能管理系统，集成了物联网传感器、边缘计算和 AI 模型，实现从数据采集、边缘处理、云端分析到智能决策的完整闭环。

### 主要特性

- 📡 **多传感器融合**：视觉、土壤、环境多源数据采集与融合
- 🚀 **边缘计算**：本地实时处理，降低延迟与带宽消耗
- 🧠 **AI 驱动**：基于深度学习的作物健康评估与决策引擎
- 🔧 **智能执行**：自动灌溉、无人机植保、环境调控一体化
- 📊 **可视化管理**：实时监控面板与智能预警系统

---

## 系统架构

AgriMind 采用四层架构设计，形成完整的智能循环：

### 1. 天基层（Sky Layer）- 数据采集与执行层
- **视觉传感器**：高清摄像头 + 多光谱成像，捕捉作物生长状态
- **土壤传感器**：温度、湿度、pH 值、EC 值监测
- **环境传感器**：空气温湿度、光照强度、CO₂ 浓度
- **执行器**：智能灌溉、无人机调度、通风/补光控制

### 2. 地基层（Edge Layer）- 边缘计算层
- **数据预处理**：清洗、降噪、标准化
- **特征提取**：
  - CNN 用于图像特征提取
  - MLP 用于数值特征提取
- **特征融合**：多模态特征级融合
- **边缘服务**：本地 REST API 服务

### 3. 云基层（Cloud Layer）- 云端 AI 层
- **模型服务**：农业大模型推理与分析
- **决策引擎**：条件触发、视觉识别、预测性决策
- **知识图谱**：
  - RAG 知识检索
  - 作物知识库
- **工具注册表**：标准化工具调用协议

### 4. 人基层（Human Layer）- 可视化与预警层
- **仪表板**：实时状态监控与数据可视化
- **预警系统**：多级别异常告警
- **通知推送**：APP、短信、邮件通知

---

## 快速开始

### 环境要求

- Python 3.9+
- pip

### 安装步骤

1. **克隆仓库**
```bash
git clone https://github.com/contentw1/agrimind.git
cd agrimind
```

2. **创建虚拟环境**
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/MacOS
python3 -m venv venv
source venv/bin/activate
```

3. **安装依赖**
```bash
pip install -e .
```

### 运行示例

```python
from agrimind.pipeline import AgriMindPipeline

# 创建 Pipeline
pipeline = AgriMindPipeline()

# 运行一次完整流程
result = pipeline.run_step()

# 连续运行
pipeline.run(steps=5, interval=10)
```

---

## 核心功能

### 1. 传感器数据采集

```python
from agrimind.sky_layer.sensors import (
    VisionSensor,
    SoilSensor,
    EnvironmentSensor
)

vision = VisionSensor(camera_ids=[0, 1])
soil = SoilSensor(channels=8)
env = EnvironmentSensor()

vision.activate()
soil.activate()
env.activate()

vision_data = vision.capture()
soil_data = soil.read_all()
env_data = env.read()
```

### 2. 特征提取与融合

```python
from agrimind.edge_layer import (
    DataPreprocessor,
    ImageFeatureExtractor,
    NumericFeatureExtractor,
    FeatureFusion
)

preprocessor = DataPreprocessor()
image_extractor = ImageFeatureExtractor()
numeric_extractor = NumericFeatureExtractor()
fusion = FeatureFusion()

processed_image = preprocessor.process_image(vision_data.image)
image_features = image_extractor.extract(processed_image)

soil_numeric = [soil.temperature, soil.moisture, soil.ph, soil.ec]
numeric_features = numeric_extractor.extract(soil_numeric)

fused_features = fusion.fuse({
    "image": image_features,
    "numeric": numeric_features
})
```

### 3. AI 决策与执行

```python
from agrimind.cloud_layer import ModelService, DecisionEngine
from agrimind.sky_layer.actuators import IrrigationSystem

model = ModelService()
engine = DecisionEngine()
irrigation = IrrigationSystem()

model_output = model.infer(fused_features)
decisions = engine.generate_decisions(model_output, context={})

for decision in decisions:
    if decision.action == "irrigate":
        irrigation.activate_zone(
            zone=decision.target,
            duration=decision.parameters["duration"]
        )
```

---

## 项目结构

```
agrimind/
├── agrimind/
│   ├── __init__.py
│   ├── pipeline.py                  # 核心编排引擎
│   ├── sky_layer/                   # 天基层
│   │   ├── __init__.py
│   │   ├── sensors/
│   │   │   ├── __init__.py
│   │   │   ├── vision_sensor.py     # 视觉传感器
│   │   │   ├── soil_sensor.py       # 土壤传感器
│   │   │   └── environment_sensor.py # 环境传感器
│   │   └── actuators/
│   │       ├── __init__.py
│   │       ├── irrigation.py        # 灌溉系统
│   │       ├── drone.py             # 无人机控制
│   │       ├── ventilation.py       # 通风/补光
│   │       └── tool_manager.py      # 工具管理
│   ├── edge_layer/                  # 地基层
│   │   ├── __init__.py
│   │   ├── fusion.py                # 特征融合
│   │   ├── preprocessing.py         # 数据预处理
│   │   ├── feature_extractors/
│   │   │   ├── __init__.py
│   │   │   ├── image_extractor.py   # 图像特征提取
│   │   │   └── numeric_extractor.py # 数值特征提取
│   │   └── edge_server.py           # 边缘服务
│   ├── cloud_layer/                 # 云基层
│   │   ├── __init__.py
│   │   ├── model_service.py         # 模型服务
│   │   ├── decision_engine.py       # 决策引擎
│   │   ├── knowledge_base/
│   │   │   ├── __init__.py
│   │   │   ├── rag_retriever.py     # RAG 检索
│   │   │   └── crop_kb.py           # 作物知识库
│   │   └── tools/
│   │       ├── __init__.py
│   │       ├── tool_registry.py     # 工具注册
│   │       └── protocol.py          # API 协议
│   └── human_layer/                 # 人基层
│       ├── __init__.py
│       ├── dashboard.py             # 仪表板
│       ├── alert_system.py          # 预警系统
│       └── notification.py          # 通知推送
├── configs/
│   ├── default.yaml                 # 默认配置
│   ├── edge_node.yaml               # 边缘节点配置
│   └── cloud_model.yaml             # 云端模型配置
├── tests/                           # 测试文件
│   ├── test_pipeline.py
│   ├── test_fusion.py
│   └── test_decision.py
├── scripts/                         # 工具脚本
│   ├── deploy_edge.py
│   └── calibrate_sensors.py
├── pyproject.toml                   # 项目配置
└── README.md
```

---

## 配置说明

### 默认配置 (configs/default.yaml)

```yaml
system:
  name: AgriMind
  log_level: INFO

sensors:
  sampling_interval: 300  # 采样间隔（秒）

edge:
  fusion:
    enabled: true

cloud:
  model:
    endpoint: "http://localhost:8000"
```

---

## 运行测试

```bash
# 安装开发依赖
pip install -e ".[dev]"

# 运行测试
pytest tests/
```

---

## 贡献指南

我们欢迎任何形式的贡献！请遵循以下步骤：

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

---

## 许可证

本项目采用 MIT 许可证 - 详见 [LICENSE](LICENSE) 文件

---

## 联系方式

- 👤 **作者**: contentw
- 🏫 **院校**: Chengdu Neusoft University
- 📚 **专业**: Artificial Intelligence
- 🌐 **个人主页**: [https://www.nsu.edu.cn/](https://www.nsu.edu.cn/)
- 📍 **位置**: Chengdu Neusoft University
- 📂 **项目主页**: [https://github.com/contentw1/agrimind](https://github.com/contentw1/agrimind)
- 🐛 **问题反馈**: [Issues](https://github.com/contentw1/agrimind/issues)

---

<p align="center">
  Made with ❤️ by contentw @ Chengdu Neusoft University
</p>
