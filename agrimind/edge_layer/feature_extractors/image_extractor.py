import torch
import torch.nn as nn
import numpy as np


class ImageFeatureExtractor(nn.Module):
    def __init__(self, input_size: tuple = (224, 224), feature_dim: int = 512):
        super().__init__()
        self.input_size = input_size
        self.feature_dim = feature_dim
        
        self.backbone = nn.Sequential(
            nn.Conv2d(3, 64, kernel_size=3, stride=2, padding=1),
            nn.ReLU(),
            nn.Conv2d(64, 128, kernel_size=3, stride=2, padding=1),
            nn.ReLU(),
            nn.Conv2d(128, 256, kernel_size=3, stride=2, padding=1),
            nn.ReLU(),
            nn.AdaptiveAvgPool2d((1, 1)),
            nn.Flatten(),
        )
        
        self.fc = nn.Linear(256, feature_dim)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        x = self.backbone(x)
        x = self.fc(x)
        return x

    def extract(self, image: np.ndarray) -> np.ndarray:
        import cv2
        
        resized = cv2.resize(image, self.input_size)
        tensor = torch.from_numpy(resized).permute(2, 0, 1).float().unsqueeze(0) / 255.0
        
        with torch.no_grad():
            features = self.forward(tensor)
        
        return features.squeeze(0).numpy()
