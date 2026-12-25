# AI-Behavior

Local AI-driven behavioral monitoring engine with a reactive avatar interface.
A Python + PySide6 desktop companion that collects system telemetry, scores
behavioral risk, and presents events through a CLI and an always-on-top avatar window.

---

## What it is

**AI-Behavior** ("Shadow") is a local behavioral-monitoring layer built around four
pillars:

| Pillar | What it does |
|--------|--------------|
| **Telemetry collection** | CPU/process and network connection sampling via `psutil` |
| **Event processing** | `EventBus` pub/sub that routes telemetry to detectors |
| **Risk scoring** | CPU-spike detection with alert emission (extensible to memory, process name, severity) |
| **Presentation layer** | Terminal CLI (`shadow/main.py`) + floating PySide6 avatar window (`shadow/avatar/ui.py`) |

It runs entirely offline on your machine — no cloud calls, no external API required.

---

## Project structure

```
AI-Behavior/
├── AI ROLE.txt          # Design intent: two complementary IA roles
├── PHASES.txt           # Roadmap (PHASE 0 done, PHASE 1 detection in progress)
├── DataBase.txt         # Example Postgres bootstrap (shadow DB / user)
├── Rapport.docx         # Project report
└── shadow/              # The engine
    ├── main.py          # CLI entry point ("Shadow >" REPL)
    ├── avatar/
    │   └── ui.py        # Frameless always-on-top avatar (PySide6)
    ├── core/
    │   ├── shadow_core.py   # EventBus wiring + BehaviorModule host
    │   ├── event_bus.py     # Pub/sub event bus
    │   ├── router.py        # Command router (process / network / monitor)
    │   └── formatter.py     # Event -> readable log formatter
    ├── modules/
    │   ├── behavior_module.py   # Threaded CPU-spike monitor
    │   ├── process_module.py    # Top processes snapshot
    │   ├── network_module.py    # Active inet connections
    │   └── file_module.py       # JSON-lines event persistence
    └── monitor/         # Reserved (monitoring hooks)
```

---

## CLI commands

From the `shadow/` directory:

```
python main.py
Shadow > monitor start     # start CPU-spike monitoring (background thread)
Shadow > monitor stop      # stop monitoring
Shadow > process list      # snapshot of top running processes
Shadow > network list      # active network connections
Shadow > events            # print captured events
Shadow > help              # list commands
Shadow > exit              # stop monitor and quit
```

Requires Python 3.10+ and `psutil` (and `PySide6` for the avatar GUI).

```
pip install psutil PySide6 rich
```

Run the avatar standalone:

```
cd shadow/avatar
python ui.py
```

---

## Status

- **PHASE 0 — Foundation** ✅ achieved: modular structure, ShadowCore, EventBus, threaded BehaviorModule, CPU spike detection, in-memory event store, CLI control.
- **PHASE 1 — Detection Engine Stabilization** 🚧 in progress: standardized event schema, multiple detection signals, alert suppression, severity system.

## Known / intentional notes

- `shadow/core/router.py` had an unreachable `return` after `monitor stop` — removed.
- `shadow/core/formatter.py` and `shadow/modules/file_module.py` were empty placeholders — implemented as a basic `EventFormatter` and JSON-lines `FileModule`.
- `shadow/monitor` is an empty reserved file left untouched.
- The GUI (PySide6) was not launched here — static review only. Test it on a machine with a display.

## License

MIT
