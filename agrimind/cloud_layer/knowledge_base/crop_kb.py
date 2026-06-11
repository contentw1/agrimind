from typing import Dict, Any


class CropKnowledgeBase:
    def __init__(self):
        self.crops = {
            "tomato": {
                "optimal_temp": (20, 30),
                "optimal_ph": (6.0, 7.0),
                "growth_days": 90,
                "water_requirement": "moderate",
            },
            "cucumber": {
                "optimal_temp": (24, 30),
                "optimal_ph": (5.5, 6.5),
                "growth_days": 60,
                "water_requirement": "high",
            },
            "lettuce": {
                "optimal_temp": (15, 20),
                "optimal_ph": (6.0, 7.0),
                "growth_days": 45,
                "water_requirement": "moderate",
            }
        }

    def get_crop_info(self, crop_name: str) -> Dict[str, Any]:
        return self.crops.get(crop_name, {})

    def list_crops(self) -> list[str]:
        return list(self.crops.keys())
