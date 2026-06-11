import numpy as np
from typing import Any


class DataPreprocessor:
    def __init__(self, denoise: bool = True, normalize: bool = True):
        self.denoise = denoise
        self.normalize = normalize

    def process_image(self, image: np.ndarray) -> np.ndarray:
        processed = image.copy()
        
        if self.denoise:
            processed = self._denoise_image(processed)
        
        if self.normalize:
            processed = self._normalize_image(processed)
        
        return processed

    def process_numeric(self, data: np.ndarray) -> np.ndarray:
        processed = data.copy()
        
        if self.normalize:
            processed = self._normalize_numeric(processed)
        
        return processed

    def _denoise_image(self, image: np.ndarray) -> np.ndarray:
        return np.clip(image + np.random.normal(0, 1, image.shape), 0, 255).astype(np.uint8)

    def _normalize_image(self, image: np.ndarray) -> np.ndarray:
        return image.astype(np.float32) / 255.0

    def _normalize_numeric(self, data: np.ndarray) -> np.ndarray:
        mean = np.mean(data, axis=0, keepdims=True)
        std = np.std(data, axis=0, keepdims=True) + 1e-8
        return (data - mean) / std
