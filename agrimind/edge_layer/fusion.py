import numpy as np
from typing import Dict, List, Any


class FeatureFusion:
    def __init__(self):
        pass

    def fuse(self, features: Dict[str, np.ndarray]) -> np.ndarray:
        feature_list = []
        for key in sorted(features.keys()):
            feat = features[key]
            if len(feat.shape) == 1:
                feat = feat.reshape(1, -1)
            feature_list.append(feat)
        
        if not feature_list:
            raise ValueError("No features provided for fusion")
        
        fused = np.concatenate(feature_list, axis=1)
        return fused.squeeze(0) if fused.shape[0] == 1 else fused
