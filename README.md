# AI-Behavior

> Local AI-driven behavioral monitoring engine with a reactive avatar interface.

[![Python 3.10+](https://img.shields.io/badge/Python-3.10%20%7C%203.11%20%7C%203.12-blue?logo=python)](https://python.org)
[![PySide6](https://img.shields.io/badge/PySide6-Qt-green?logo=qt)](https://qt.io)
[![CI](https://github.com/BabaYaga0010/ai-behavior/actions/workflows/ci.yml/badge.svg)](https://github.com/BabaYaga0010/ai-behavior/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**AI-Behavior** ("Shadow") is a local behavioral-monitoring layer for the desktop.
It collects system telemetry (CPU, processes, network connections), scores
behavioral risk, and presents events through a terminal CLI and a floating
PySide6 avatar window — entirely offline, no cloud calls required.

---

## What it does

| Pillar | Responsibility |
|--------|----------------|
| **Telemetry collection** | CPU and process sampling via `psutil`, active inet connection listing |
| **Event processing** | Pub/sub `EventBus` routes telemetry to detector modules |
| **Risk scoring** | CPU-spike detection with severity alert emission |
| **Intelligence layer** | Event persistence (JSON-lines) + human-readable formatting |
| **Presentation layer** | Terminal REPL (`shadow/main.py`) + always-on-top avatar UI (`shadow/avatar/ui.py`) |

---

## Project structure

```
AI-Behavior/
├── .github/
│   ├── ISSUE_TEMPLATE/        # bug report & feature request templates
│   ├── pull_request_template.md
│   └── workflows/
│       └── ci.yml             # Python lint + compile + import smoke test
├── AI ROLE.txt                # Design intent: two complementary AI roles
├── CONTRIBUTING.md            # Contribution guide & commit conventions
├── CODE_OF_CONDUCT.md         # Contributor Covenant v2.1
├── DATA_BASE.txt              # Example Postgres bootstrap (shadow DB / user)
├── LICENSE                    # MIT
├── PHASES.txt                 # Roadmap (PHASE 0 done, PHASE 1 in progress)
├── README.md                  # This file
├── Rapport.docx               # Project report
├── SECURITY.md                # Private vulnerability reporting policy
├── shadow/                    # The engine
│   ├── main.py                # CLI entry point ("Shadow >" REPL)
│   ├── avatar/
│   │   ├── ui.py              # Frameless always-on-top avatar (PySide6)
│   │   └── avatar.png
│   ├── core/
│   │   ├── shadow_core.py     # EventBus wiring + BehaviorModule host
│   │   ├── event_bus.py       # Pub/sub event bus
│   │   ├── router.py          # Command router (process / network / monitor)
│   │   └── formatter.py       # Event -> readable log formatter
│   ├── modules/
│   │   ├── behavior_module.py # Threaded CPU-spike monitor
│   │   ├── process_module.py  # Top processes snapshot
│   │   ├── network_module.py  # Active inet connections
│   │   └── file_module.py     # JSON-lines event persistence
│   └── monitor/               # Reserved (monitoring hooks)
```

---

## CLI commands

From the `shadow/` directory:

```bash
python main.py
Shadow > monitor start     # start CPU-spike monitoring (background thread)
Shadow > monitor stop      # stop monitoring
Shadow > process list      # snapshot of top running processes
Shadow > network list      # active network connections
Shadow > events            # print captured events
Shadow > help              # list commands
Shadow > exit              # stop monitor and quit
```

Run the avatar standalone:

```bash
cd shadow/avatar
python ui.py
```

---

## Setup

```bash
# Clone
git clone https://github.com/BabaYaga0010/ai-behavior.git
cd ai-behavior

# Create a virtual environment
python -m venv venv
source venv/bin/activate   # Linux/macOS
# venv\Scripts\activate    # Windows

# Install dependencies
pip install psutil PySide6 rich

# Compile-check
python -m compileall -q shadow/

# Run the CLI
python shadow/main.py
```

---

## CI

Every push and pull request runs on GitHub Actions across Python 3.10–3.12:
- flake8 linting
- Python `compileall` syntax checks
- Import smoke test for all core modules

View results: [Actions tab](https://github.com/BabaYaga0010/ai-behavior/actions)

---

## Roadmap

See [PHASES.txt](PHASES.txt). Currently PHASE 0 (Foundation) is complete and
PHASE 1 (Detection Engine Stabilization) is in progress:

- [x] Modular structure, ShadowCore, EventBus
- [x] Threaded BehaviorModule with CPU spike detection
- [x] In-memory event store + CLI control
- [ ] Standardized event schema (uuid, severity, source, timestamp, data)
- [ ] Memory spike + suspicious process-name detection
- [ ] Alert suppression (per-PID cooldown, duplicate detection)
- [ ] Severity system (INFO / WARNING / HIGH / CRITICAL)
- [ ] Risk scoring engine (`core/risk_engine.py`)
- [ ] Event correlation (CPU spike + network spike within window → escalate)

---

## Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for
the workflow, local checks, and commit conventions. All contributors are
expected to follow the [Code of Conduct](CODE_OF_CONDUCT.md).

---

## License

MIT — see [LICENSE](LICENSE).
