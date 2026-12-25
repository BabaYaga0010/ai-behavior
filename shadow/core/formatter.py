"""Event formatter for Shadow Core.

Turns raw event dicts (produced by :class:`core.event_bus.EventBus`) into
stable, human-readable strings for the CLI / avatar presentation layer.
"""

from datetime import datetime


class EventFormatter:
    """Format monitoring events into readable log lines."""

    SEVERITY_ICON = {
        "INFO": "\u2139",
        "WARNING": "\u26a0",
        "HIGH": "\u26a1",
        "CRITICAL": "\u25cf",
    }

    def format(self, event):
        """Return a single-line string for ``event``."""
        etype = event.get("type", "unknown")
        data = event.get("data", {}) or {}
        ts = event.get("timestamp") or datetime.utcnow().isoformat()
        severity = data.get("severity", "INFO")
        icon = self.SEVERITY_ICON.get(severity, "\u2139")

        parts = [f"{ts} {icon} [{severity}] {etype}"]
        for key in ("pid", "process", "cpu", "message"):
            if key in data:
                parts.append(f"{key}={data[key]}")
        return " | ".join(parts)

    def format_events(self, events):
        """Format a list of events into a multi-line string."""
        return "\n".join(self.format(e) for e in events) if events else "(no events)"
