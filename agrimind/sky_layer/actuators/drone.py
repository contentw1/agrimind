import time
from typing import Dict, Tuple, Optional
from dataclasses import dataclass


@dataclass
class DroneCommand:
    task_type: str
    target_zone: str
    payload: Optional[str] = None
    coordinates: Optional[Tuple[float, float]] = None


@dataclass
class DroneStatus:
    is_available: bool
    battery: float
    current_task: Optional[DroneCommand] = None
    position: Tuple[float, float] = (0.0, 0.0)


class DroneController:
    def __init__(self, max_payload: float = 5.0):
        self.max_payload = max_payload
        self.status = DroneStatus(
            is_available=True,
            battery=100.0
        )

    def dispatch(self, command: DroneCommand) -> bool:
        if not self.status.is_available:
            return False
        
        if command.payload and len(command.payload) > self.max_payload:
            return False
        
        self.status.is_available = False
        self.status.current_task = command
        return True

    def return_to_base(self):
        self.status.is_available = True
        self.status.current_task = None

    def get_status(self) -> DroneStatus:
        return self.status
