import time
from typing import Dict, Any
import numpy as np
from dataclasses import dataclass


@dataclass
class VisionData:
    timestamp: float
    camera_id: int
    image: np.ndarray
    metadata: Dict[str, Any]


class VisionSensor:
    def __init__(self, camera_ids: list = None):
        self.camera_ids = camera_ids or [0]
        self.is_active = False

    def activate(self):
        self.is_active = True

    def deactivate(self):
        self.is_active = False

    def capture(self, camera_id: int = 0) -> VisionData:
        if not self.is_active:
            raise RuntimeError("Vision sensor is not active")
        
        timestamp = time.time()
        image = np.random.randint(0, 256, (480, 640, 3), dtype=np.uint8)
        
        metadata = {
            "resolution": (640, 480),
            "exposure": 0.01,
            "iso": 100,
        }
        
        return VisionData(
            timestamp=timestamp,
            camera_id=camera_id,
            image=image,
            metadata=metadata
        )

    def capture_all(self) -> list[VisionData]:
        return [self.capture(cid) for cid in self.camera_ids]
