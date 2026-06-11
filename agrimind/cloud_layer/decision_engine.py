from typing import Dict, Any, List
from dataclasses import dataclass


@dataclass
class Decision:
    action: str
    target: str
    parameters: Dict[str, Any]
    priority: int = 5


class DecisionEngine:
    def __init__(self):
        pass

    def generate_decisions(self, model_output: Any, context: Dict[str, Any]) -> List[Decision]:
        decisions = []
        
        if model_output.irrigation_suggestion > 30:
            decisions.append(
                Decision(
                    action="irrigate",
                    target="zone_A",
                    parameters={"duration": int(model_output.irrigation_suggestion)},
                    priority=3
                )
            )
        
        max_disease = max(model_output.disease_risk.items(), key=lambda x: x[1])
        if max_disease[1] > 0.7:
            decisions.append(
                Decision(
                    action="dispatch_drone",
                    target="zone_B",
                    parameters={"task_type": "spray", "disease": max_disease[0]},
                    priority=1
                )
            )
        
        return decisions
