import time
from typing import Dict, List
from dataclasses import dataclass


@dataclass
class SoilData:
    timestamp: float
    channel: int
    temperature: float
    moisture: float
    ph: float
    ec: float


class SoilSensor:
    def __init__(self, channels: int = 8):
        self.channels = channels
        self.is_active = False

    def activate(self):
        self.is_active = True

    def deactivate(self):
        self.is_active = False

    def read_channel(self, channel: int) -> SoilData:
        if not self.is_active:
            raise RuntimeError("Soil sensor is not active")
        
        timestamp = time.time()
        temperature = np.random.uniform(15, 35)
        moisture = np.random.uniform(20, 80)
        ph = np.random.uniform(5.5, 7.5)
        ec = np.random.uniform(0.5, 2.5)
        
        return SoilData(
            timestamp=timestamp,
            channel=channel,
            temperature=temperature,
            moisture=moisture,
            ph=ph,
            ec=ec
        )

    def read_all(self) -> List[SoilData]:
        return [self.read_channel(ch) for ch in range(self.channels)]


import numpy as np
