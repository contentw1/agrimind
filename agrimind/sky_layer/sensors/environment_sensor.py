import time
from typing import Dict
from dataclasses import dataclass
import numpy as np


@dataclass
class EnvironmentData:
    timestamp: float
    air_temperature: float
    air_humidity: float
    light_intensity: float
    co2_concentration: float


class EnvironmentSensor:
    def __init__(self):
        self.is_active = False

    def activate(self):
        self.is_active = True

    def deactivate(self):
        self.is_active = False

    def read(self) -> EnvironmentData:
        if not self.is_active:
            raise RuntimeError("Environment sensor is not active")
        
        timestamp = time.time()
        air_temperature = np.random.uniform(18, 32)
        air_humidity = np.random.uniform(40, 90)
        light_intensity = np.random.uniform(0, 100000)
        co2_concentration = np.random.uniform(300, 1500)
        
        return EnvironmentData(
            timestamp=timestamp,
            air_temperature=air_temperature,
            air_humidity=air_humidity,
            light_intensity=light_intensity,
            co2_concentration=co2_concentration
        )
