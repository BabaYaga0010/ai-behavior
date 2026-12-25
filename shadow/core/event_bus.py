# core/event_bus.py
from datetime import datetime


class EventBus:
    def __init__(self):
        self.listeners = []

    def register(self, callback):
        self.listeners.append(callback)

    def emit(self, event_type, data):
        event = {
            "type": event_type,
            "timestamp": datetime.utcnow().isoformat(),
            "data": data,
        }

        for listener in self.listeners:
            listener(event)