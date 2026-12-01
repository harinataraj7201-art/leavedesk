import asyncio
from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass
class Notification:
    recipient: str
    event: str
    message: str
    read: bool = False


class Notifier(ABC):
    @abstractmethod
    async def send(self, notification):
        pass


class EmailNotifier(Notifier):
    async def send(self, notification):
        await asyncio.sleep(1)  # pretend sending takes 1 second
        print(f"[Email] To {notification.recipient}: {notification.message}")


class InAppNotifier(Notifier):
    def __init__(self):
        self.inbox = []

    async def send(self, notification):
        await asyncio.sleep(1)
        self.inbox.append(notification)
        print(f"[In-app] To {notification.recipient}: {notification.message}")