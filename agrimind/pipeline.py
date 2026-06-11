import time
from typing import Dict, Any, List
import yaml
from pathlib import Path

from agrimind.sky_layer import (
    VisionSensor,
    SoilSensor,
    EnvironmentSensor,
    IrrigationSystem,
    DroneController,
    VentilationSystem,
    ToolManager,
)
from agrimind.edge_layer import (
    FeatureFusion,
    DataPreprocessor,
    ImageFeatureExtractor,
    NumericFeatureExtractor,
    EdgeServer,
)
from agrimind.cloud_layer import (
    ModelService,
    DecisionEngine,
    RAGRetriever,
    CropKnowledgeBase,
    ToolRegistry,
    Protocol,
)
from agrimind.human_layer import (
    Dashboard,
    AlertSystem,
    NotificationService,
)


class AgriMindPipeline:
    def __init__(self, config_path: str = "configs/default.yaml"):
        self.config = self._load_config(config_path)
        self._init_components()

    def _load_config(self, config_path: str) -> Dict[str, Any]:
        with open(config_path, "r") as f:
            return yaml.safe_load(f)

    def _init_components(self):
        self.vision_sensor = VisionSensor(
            camera_ids=self.config["sensors"]["vision_sensor"]["camera_ids"]
        )
        self.soil_sensor = SoilSensor(
            channels=self.config["sensors"]["soil_sensor"]["channels"]
        )
        self.environment_sensor = EnvironmentSensor()
        
        self.irrigation = IrrigationSystem(
            zones=self.config["actuators"]["irrigation"]["zones"]
        )
        self.drone = DroneController(
            max_payload=self.config["actuators"]["drone"]["max_payload"]
        )
        self.ventilation = VentilationSystem(
            zones=self.config["actuators"]["ventilation"]["zones"]
        )
        self.tool_manager = ToolManager()
        
        self.preprocessor = DataPreprocessor(
            denoise=self.config["edge"]["preprocessing"]["denoise"],
            normalize=self.config["edge"]["preprocessing"]["normalize"]
        )
        self.image_extractor = ImageFeatureExtractor()
        self.numeric_extractor = NumericFeatureExtractor()
        self.fusion = FeatureFusion()
        
        self.model_service = ModelService(
            model_name=self.config["cloud"]["model"]["name"]
        )
        self.decision_engine = DecisionEngine()
        self.rag_retriever = RAGRetriever(
            top_k=self.config["cloud"]["rag"]["top_k"]
        )
        self.crop_kb = CropKnowledgeBase()
        self.tool_registry = ToolRegistry()
        
        self.dashboard = Dashboard(
            port=self.config["human"]["dashboard"]["port"]
        )
        self.alert_system = AlertSystem()
        self.notification = NotificationService()

    def run_step(self) -> Dict[str, Any]:
        print("=== AgriMind Pipeline Step ===")
        
        self.vision_sensor.activate()
        self.soil_sensor.activate()
        self.environment_sensor.activate()
        
        vision_data = self.vision_sensor.capture()
        soil_data = self.soil_sensor.read_channel(0)
        env_data = self.environment_sensor.read()
        
        processed_image = self.preprocessor.process_image(vision_data.image)
        soil_numeric = [
            soil_data.temperature,
            soil_data.moisture,
            soil_data.ph,
            soil_data.ec,
            env_data.air_temperature,
            env_data.air_humidity
        ]
        processed_numeric = self.preprocessor.process_numeric(soil_numeric)
        
        image_features = self.image_extractor.extract(processed_image)
        numeric_features = self.numeric_extractor.extract(processed_numeric)
        
        fused_features = self.fusion.fuse({
            "image": image_features,
            "numeric": numeric_features
        })
        
        model_output = self.model_service.infer(fused_features)
        print(f"Model Output: {model_output}")
        
        decisions = self.decision_engine.generate_decisions(model_output, {})
        print(f"Generated Decisions: {decisions}")
        
        self.dashboard.update_data("model_output", model_output.__dict__)
        self.dashboard.update_data("decisions", [d.__dict__ for d in decisions])
        
        self.vision_sensor.deactivate()
        self.soil_sensor.deactivate()
        self.environment_sensor.deactivate()
        
        return {
            "model_output": model_output,
            "decisions": decisions
        }

    def run(self, steps: int = 1, interval: float = 5.0):
        try:
            for i in range(steps):
                self.run_step()
                if i < steps - 1:
                    time.sleep(interval)
        except KeyboardInterrupt:
            print("\nPipeline stopped by user.")
