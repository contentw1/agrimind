import torch
import torch.nn as nn
import numpy as np


class NumericFeatureExtractor(nn.Module):
    def __init__(self, input_dim: int = 6, hidden_dim: int = 128, feature_dim: int = 128):
        super().__init__()
        self.input_dim = input_dim
        self.hidden_dim = hidden_dim
        self.feature_dim = feature_dim
        
        self.mlp = nn.Sequential(
            nn.Linear(input_dim, hidden_dim),
            nn.ReLU(),
            nn.Linear(hidden_dim, hidden_dim),
            nn.ReLU(),
            nn.Linear(hidden_dim, feature_dim),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.mlp(x)

    def extract(self, data: np.ndarray) -> np.ndarray:
        tensor = torch.from_numpy(data).float().unsqueeze(0)
        
        with torch.no_grad():
            features = self.forward(tensor)
        
        return features.squeeze(0).numpy()
