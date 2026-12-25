"""File-backed persistence for Shadow Core events.

Appends monitoring events to a JSON-lines log so they survive a restart.
"""


class FileModule:
    def __init__(self, path="shadow_events.jsonl"):
        self.path = path

    def append(self, event):
        """Append a single event as one JSON line."""
        import json

        with open(self.path, "a", encoding="utf-8") as handle:
            handle.write(json.dumps(event, ensure_ascii=False) + "\n")

    def append_many(self, events):
        """Append many events."""
        for event in events:
            self.append(event)

    def read(self, limit=None):
        """Read events from the log, newest first."""
        import json
        import os

        if not os.path.exists(self.path):
            return []
        with open(self.path, "r", encoding="utf-8") as handle:
            events = [json.loads(line) for line in handle if line.strip()]
        if limit is not None:
            events = events[-limit:]
        return events
