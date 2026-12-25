"""Smoke tests for AI-Behavior core modules.

Run with:  PYTHONPATH=shadow python -m pytest tests/ -v
Or directly: PYTHONPATH=shadow python tests/test_core_modules.py
"""

import os
import tempfile

from core.event_bus import EventBus
from core.router import Router
from core.shadow_core import ShadowCore
from core.formatter import EventFormatter
from modules.behavior_module import BehaviorModule
from modules.process_module import ProcessModule
from modules.network_module import NetworkModule
from modules.file_module import FileModule


def test_event_bus_emits_to_listener():
    bus = EventBus()
    received = []
    bus.register(received.append)
    bus.emit("cpu_spike", {"pid": 123, "process": "test", "cpu": 99.0})
    assert len(received) == 1
    assert received[0]["type"] == "cpu_spike"
    assert received[0]["data"]["pid"] == 123


def test_shadow_core_stores_events():
    core = ShadowCore()
    core.event_bus.emit("cpu_spike", {"pid": 1, "process": "x", "cpu": 90.0})
    assert len(core.events) == 1
    assert core.events[0]["type"] == "cpu_spike"


def test_router_process_list_returns_dict():
    core = ShadowCore()
    router = Router(core)
    result = router.handle("process list")
    assert result["type"] == "process_list"
    assert isinstance(result["data"], list)


def test_router_network_list_returns_dict():
    core = ShadowCore()
    router = Router(core)
    result = router.handle("network list")
    assert result["type"] == "network_list"
    assert isinstance(result["data"], list)


def test_router_monitor_start_stop():
    core = ShadowCore()
    router = Router(core)
    assert router.handle("monitor cpu") == {"type": "monitor_start"}
    assert router.handle("monitor stop") == {"type": "monitor_stop"}


def test_router_unknown_command():
    core = ShadowCore()
    router = Router(core)
    result = router.handle("nonsense command here")
    assert result == {"error": "Unknown command"}


def test_formatter_produces_string():
    fmt = EventFormatter()
    event = {
        "type": "cpu_spike",
        "timestamp": "2026-01-01T00:00:00",
        "data": {"severity": "HIGH", "pid": 7, "process": "stress", "cpu": 95.0},
    }
    text = fmt.format(event)
    assert "cpu_spike" in text
    assert "HIGH" in text
    assert "95.0" in text


def test_file_module_append_and_read():
    fd, path = tempfile.mkstemp(suffix=".jsonl")
    os.close(fd)
    try:
        fm = FileModule(path=path)
        fm.append({"type": "test", "data": {"k": "v"}})
        fm.append_many([{"type": "a"}, {"type": "b"}])
        events = fm.read()
        assert len(events) == 3
        assert events[-1]["type"] == "b"
    finally:
        os.unlink(path)


def test_process_module_returns_limited_list():
    pm = ProcessModule()
    procs = pm.list_processes(limit=3)
    assert len(procs) <= 3
    if procs:
        assert set(procs[0].keys()) >= {"pid", "name", "cpu", "memory_mb"}


def test_network_module_returns_list():
    nm = NetworkModule()
    conns = nm.list_connections()
    assert isinstance(conns, list)


if __name__ == "__main__":
    import sys

    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    passed = 0
    failed = 0
    for t in tests:
        try:
            t()
            passed += 1
            print(f"PASS: {t.__name__}")
        except Exception as e:
            failed += 1
            print(f"FAIL: {t.__name__}: {e}")
    print(f"\n{passed} passed, {failed} failed out of {len(tests)}")
    sys.exit(0 if failed == 0 else 1)
