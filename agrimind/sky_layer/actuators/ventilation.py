import time
from typing import List, Dict
from dataclasses import dataclass


@dataclass
class VentilationCommand:
    zone: str
    action: str
    intensity: int = 50


@dataclass
class VentilationStatus:
    zone: str
    fan_speed: int
    is_open: bool


class VentilationSystem:
    def __init__(self, zones: List[str] = None):
        self.zones = zones or ["A", "B", "C"]
        self.status: Dict[str, VentilationStatus] = {
            zone: VentilationStatus(
                zone=zone,
                fan_speed=0,
                is_open=False
            )
            for zone in self.zones
        }

    def execute(self, command: VentilationCommand) -> bool:
        if command.zone not in self.zones:
            return False
        
        zone_status = self.status[command.zone]
        
        if command.action == "open":
            zone_status.is_open = True
            zone_status.fan_speed = command.intensity
        elif command.action == "close":
            zone_status.is_open = False
            zone_status.fan_speed = 0
        elif command.action == "set_speed":
            zone_status.fan_speed = command.intensity
        
        return True

    def get_status(self, zone: str = None) -> List[VentilationStatus]:
        if zone:
            return [self.status[zone]] if zone in self.zones else []
        return list(self.status.values())
