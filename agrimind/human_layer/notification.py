from typing import Dict, Any
from dataclasses import dataclass


@dataclass
class Notification:
    type: str
    recipient: str
    subject: str
    message: str


class NotificationService:
    def __init__(self):
        self.sms_enabled = False
        self.email_enabled = True
        self.app_enabled = True

    def send(self, notification: Notification) -> bool:
        print(f"Sending {notification.type} notification to {notification.recipient}: {notification.subject}")
        return True

    def send_sms(self, phone: str, message: str) -> bool:
        if not self.sms_enabled:
            return False
        return self.send(Notification(type="sms", recipient=phone, subject="AgriMind Alert", message=message))

    def send_email(self, email: str, subject: str, message: str) -> bool:
        if not self.email_enabled:
            return False
        return self.send(Notification(type="email", recipient=email, subject=subject, message=message))

    def send_app_notification(self, user_id: str, message: str) -> bool:
        if not self.app_enabled:
            return False
        return self.send(Notification(type="app", recipient=user_id, subject="AgriMind Alert", message=message))
