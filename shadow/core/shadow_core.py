from core.event_bus import EventBus
from modules.behavior_module import BehaviorModule


class ShadowCore:
    def __init__(self):
        self.event_bus = EventBus()
        self.events = []

        # Register internal event handler
        self.event_bus.register(self.handle_event)

        # Initialize modules
        self.behavior = BehaviorModule(self.event_bus)

    def handle_event(self, event):
        # Store event (B)
        self.events.append(event)

        # Print alert (A)
        if event["type"] == "cpu_spike":
            data = event["data"]
            print(
                f"[ALERT] High CPU usage detected: "
                f"{data['process']} (PID {data['pid']}) "
                f"CPU={data['cpu']}%"
            )

    def start_behavior(self):
        self.behavior.start()

    def stop_behavior(self):
        self.behavior.stop()