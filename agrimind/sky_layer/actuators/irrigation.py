import time
from typing import List, Dict
from dataclasses import dataclass


@dataclass
class IrrigationCommand:
    zone: str
    duration: int
    pressure: float = 1.0


@dataclass
class IrrigationStatus:
    zone: str
    is_running: bool
    remaining_time: int
    last_activated: float


class IrrigationSystem:
    def __init__(self, zones: List[str] = None):
        self.zones = zones or ["A", "B", "C"]
        self.status: Dict[str, IrrigationStatus] = {
            zone: IrrigationStatus(
                zone=zone,
                is_running=False,
                remaining_time=0,
                last_activated=0.0
            )
            for zone in self.zones
        }

    def activate_zone(self, command: IrrigationCommand) -> bool:
        if command.zone not in self.zones:
            return False
        
        zone_status = self.status[command.zone]
        zone_status.is_running = True
        zone_status.remaining_time = command.duration
        zone_status.last_activated = time.time()
        return True

    def deactivate_zone(self, zone: str) -> bool:
        if zone not in self.zones:
            return False
        
        self.status[zone].is_running = False
        self.status[zone].remaining_time = 0
        return True

    def get_status(self, zone: str = None) -> List[IrrigationStatus]:
        if zone:
            return [self.status[zone]] if zone in self.zones else []
        return list(self.status.values())
