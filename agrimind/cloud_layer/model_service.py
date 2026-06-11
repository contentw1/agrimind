import numpy as np
from typing import Dict, Any, List
from dataclasses import dataclass


@dataclass
class ModelOutput:
    growth_stage: str
    disease_risk: Dict[str, float]
    irrigation_suggestion: float
    fertilizer_suggestion: Dict[str, float]
    yield_prediction: float


class ModelService:
    def __init__(self, model_name: str = "agrimind-large-v1"):
        self.model_name = model_name

    def infer(self, features: np.ndarray) -> ModelOutput:
        growth_stages = ["seedling", "vegetative", "flowering", "fruiting", "mature"]
        
        return ModelOutput(
            growth_stage=np.random.choice(growth_stages),
            disease_risk={
                "powdery_mildew": np.random.uniform(0, 1),
                "rust": np.random.uniform(0, 1),
                "blight": np.random.uniform(0, 1),
            },
            irrigation_suggestion=np.random.uniform(0, 60),
            fertilizer_suggestion={
                "nitrogen": np.random.uniform(0, 50),
                "phosphorus": np.random.uniform(0, 30),
                "potassium": np.random.uniform(0, 40),
            },
            yield_prediction=np.random.uniform(5000, 15000)
        )
