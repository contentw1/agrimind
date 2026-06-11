from typing import List, Dict, Any
from dataclasses import dataclass
from enum import Enum


class AlertSeverity(Enum):
    LOW = 1
    MEDIUM = 2
    HIGH = 3
    CRITICAL = 4


@dataclass
class Alert:
    id: str
    severity: AlertSeverity
    title: str
    message: str
    timestamp: float
    metadata: Dict[str, Any] = None


class AlertSystem:
    def __init__(self):
        self.alerts: List[Alert] = []
        self.subscribers = []

    def add_alert(self, alert: Alert):
        self.alerts.append(alert)
        self._notify_subscribers(alert)

    def get_alerts(self, severity: AlertSeverity = None) -> List[Alert]:
        if severity:
            return [a for a in self.alerts if a.severity == severity]
        return self.alerts

    def clear_alerts(self):
        self.alerts = []

    def _notify_subscribers(self, alert: Alert):
        for subscriber in self.subscribers:
            subscriber(alert)
