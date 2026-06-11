from typing import List, Dict, Any
import numpy as np


class RAGRetriever:
    def __init__(self, top_k: int = 5):
        self.top_k = top_k
        self.knowledge_base = [
            {"id": 1, "content": "Tomato plants need consistent moisture, especially during fruiting stage.", "tags": ["tomato", "irrigation"]},
            {"id": 2, "content": "Powdery mildew thrives in high humidity and moderate temperatures.", "tags": ["disease", "powdery_mildew"]},
            {"id": 3, "content": "Optimal pH range for most crops is 6.0 to 7.0.", "tags": ["soil", "ph"]},
            {"id": 4, "content": "Nitrogen deficiency causes yellowing of older leaves.", "tags": ["nutrient", "nitrogen"]},
            {"id": 5, "content": "Cucumbers require high light intensity for good yield.", "tags": ["cucumber", "light"]},
        ]

    def retrieve(self, query: str) -> List[Dict[str, Any]]:
        scores = np.random.rand(len(self.knowledge_base))
        top_indices = scores.argsort()[-self.top_k:][::-1]
        return [self.knowledge_base[i] for i in top_indices]
