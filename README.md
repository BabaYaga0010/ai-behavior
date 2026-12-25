# AI-Behavior — Shadow Behavioral Monitoring Engine

> Local AI-driven behavioral monitoring engine with a reactive avatar interface.
> Collect system telemetry, score behavioral risk, and present events through a
> terminal CLI and a floating PySide6 avatar window — entirely offline.

[![Python 3.10+](https://img.shields.io/badge/Python-3.10%20%7C%203.11%20%7C%203.12-blue?logo=python)](https://www.python.org/)
[![PySide6](https://img.shields.io/badge/PySide6-Qt%206-green?logo=qt)](https://www.qt.io/)
[![rich](https://img.shields.io/badge/rich-CLI%20tables-purple?logo=python)](https://textual.readthedocs.io/)
[![psutil](https://img.shields.io/badge/psutil-System%20monitoring-lightgrey?logo=python)](https://github.com/giampaolo/psutil)
[![CI](https://github.com/BabaYaga0010/ai-behavior/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/BabaYaga0010/ai-behavior/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Code of Conduct](https://img.shields.io/badge/Contributor%20Covenant-v2.1-ff69b4.svg)](CODE_OF_CONDUCT.md)

---

## Table of Contents

- [Overview](#overview)
- [Core Pillars](#core-pillars)
- [Features](#features)
- [Architecture](#architecture)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [CI/CD Pipeline](#ci-cd-pipeline)
- [Roadmap](#roadmap)
- [Contributing](#contributing)
- [Code of Conduct](#code-of-conduct)
- [Security Policy](#security-policy)
- [License](#license)
- [Support](#support)

---

## Overview

**AI-Behavior** (codename: **Shadow**) is a local, AI-driven behavioral monitoring
engine designed to run entirely on your machine — no cloud calls, no external API
keys, no telemetry sent anywhere. It collects system telemetry (CPU, processes,
network connections), processes events through a pub/sub event bus, scores
behavioral risk, and presents findings through two presentation layers:

1. **Terminal CLI** — a `Shadow >` REPL for live monitoring and event inspection
2. **Avatar UI** — a frameless, always-on-top PySide6 window that reacts to
   system events in real time

Shadow is designed as a foundation layer for local AI companions, behavioral
analytics, and system observability tools that must respect privacy and operate
offline.

---

## Core Pillars

| Pillar | Responsibility | Key Files |
|--------|---------------|-----------|
| **Telemetry collection** | CPU and process sampling via `psutil`, active inet connection listing | `shadow/modules/process_module.py`, `shadow/modules/network_module.py` |
| **Event processing** | Pub/sub `EventBus` routes telemetry to detector modules | `shadow/core/event_bus.py` |
| **Risk scoring** | CPU-spike detection with severity alert emission | `shadow/modules/behavior_module.py`, `shadow/core/shadow_core.py` |
| **Intelligence layer** | Event persistence (JSON-lines) + human-readable formatting | `shadow/modules/file_module.py`, `shadow/core/formatter.py` |
| **Presentation layer** | Terminal REPL + always-on-top avatar UI | `shadow/main.py`, `shadow/avatar/ui.py` |

---

## Features

### ✅ Implemented (PHASE 0 — Foundation)

- Modular Python package structure (`shadow/core/`, `shadow/modules/`, `shadow/avatar/`)
- `ShadowCore` — central engine wiring `EventBus` + `BehaviorModule`
- `EventBus` — pub/sub event bus with listener registration and `emit()`
- `BehaviorModule` — threaded CPU-spike monitor with configurable threshold and interval
- `ProcessModule` — snapshot of top running processes (PID, name, CPU%, memory MB)
- `NetworkModule` — active inet network connection listing
- CPU spike detection with alert emission to the event bus
- In-memory event store accessible via CLI (`events` command)
- Terminal CLI (`shadow/main.py`) with `monitor start/stop`, `process list`, `network list`, `events`, `help`, `exit`
- Frameless, always-on-top PySide6 avatar window (`shadow/avatar/ui.py`) with drag-to-move, edge-snap, and click-through toggle
- `EventFormatter` — turns raw event dicts into readable log lines
- `FileModule` — JSON-lines event persistence to disk

### 🚧 In Progress (PHASE 1 — Detection Engine Stabilization)

- Standardized event schema (`id`, `type`, `severity`, `source`, `timestamp`, `data`)
- Multiple detection signals: memory spike, suspicious process names, long-running high resource usage
- Alert suppression: per-PID cooldown, duplicate detection, rate limiting
- Severity system: INFO / WARNING / HIGH / CRITICAL

### 📋 Planned (PHASE 2 — Risk & Correlation Layer)

- `core/risk_engine.py` — per-PID risk scoring (CPU spike +20, memory spike +20, suspicious name +40)
- Event correlation: CPU spike + network spike within time window → escalate severity
- Persistent event store with query capabilities

---

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                   Presentation Layer                        │
│  ┌──────────────┐         ┌─────────────────────────────┐   │
│  │ Terminal CLI │         │      Avatar UI (PySide6)    │   │
│  │  "Shadow >"  │         │  Frameless · Always-on-top  │   │
│  └──────┬───────┘         └──────────────┬──────────────┘   │
│         │                               │                    │
│         └──────────────┬────────────────┘                    │
│                        ▼                                     │
┌─────────────────────────────────────────────────────────────┐
│                    ShadowCore (Engine)                      │
│  ┌─────────────────┐    ┌─────────────────────────────┐   │
│  │   EventBus      │───▶│     BehaviorModule          │   │
│  │  (pub/sub bus)  │    │  (threaded CPU monitor)     │   │
│  └─────────────────┘    └──────────────┬──────────────┘   │
│         ▲                               │                  │
│         │                               ▼                  │
│  ┌─────────────────┐         ┌─────────────────────────────┐   │
│  │   FileModule    │◀──────│   EventFormatter            │   │
│  │ (JSON-lines IO) │         │ (event → readable text)   │   │
│  └─────────────────┘         └─────────────────────────────┘   │
│         ▲                               ▲                    │
│         │                               │                    │
│  ┌─────────────────┐         ┌─────────────────────────────┐   │
│  │  ProcessModule  │         │   NetworkModule           │   │
│  │ (top processes) │         │   (inet connections)      │   │
│  └─────────────────┘         └─────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
```

Data flow:
1. `BehaviorModule` polls `psutil` every N seconds, emits `cpu_spike` events on `EventBus`
2. `ShadowCore` subscribes to `EventBus`, stores events in-memory, prints alerts
3. `ProcessModule` / `NetworkModule` provide on-demand snapshots via the `Router`
4. `FileModule` appends events to a JSON-lines log for persistence
5. `EventFormatter` converts events to human-readable CLI output
6. CLI reads from `ShadowCore.events`; Avatar UI reacts to events visually

---

## Project Structure

```
AI-Behavior/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug_report.md
│   │   └── feature_request.md
│   ├── pull_request_template.md
│   └── workflows/
│       └── ci.yml                    # Python lint + compile + import smoke test
├── AI ROLE.txt                       # Design intent: two complementary AI roles
├── CONTRIBUTING.md                   # Contribution guide & commit conventions
├── CODE_OF_CONDUCT.md                # Contributor Covenant v2.1
├── DataBase.txt                      # Example Postgres bootstrap (shadow DB / user)
├── LICENSE                           # MIT
├── PHASES.txt                        # Roadmap (PHASE 0 done, PHASE 1 in progress)
├── README.md                         # This file
├── Rapport.docx                      # Project report
├── SECURITY.md                       # Private vulnerability reporting policy
└── shadow/                           # The engine
    ├── main.py                       # CLI entry point ("Shadow >" REPL)
    ├── avatar/
    │   ├── ui.py                     # Frameless always-on-top avatar (PySide6)
    │   └── avatar.png                # Avatar image asset
    ├── core/
    │   ├── __init__.py
    │   ├── shadow_core.py            # EventBus wiring + BehaviorModule host
    │   ├── event_bus.py              # Pub/sub event bus
    │   ├── router.py                 # Command router (process / network / monitor)
    │   └── formatter.py              # Event → readable log formatter
    ├── modules/
    │   ├── __init__.py
    │   ├── behavior_module.py        # Threaded CPU-spike monitor
    │   ├── process_module.py         # Top processes snapshot
    │   ├── network_module.py         # Active inet connections
    │   └── file_module.py            # JSON-lines event persistence
    ├── tests/
    │   └── test_core_modules.py      # 10 smoke tests (all passing)
    └── monitor/                      # Reserved (monitoring hooks)
```

---

## Prerequisites

- **Python 3.10 or higher** (3.11 / 3.12 also supported via CI matrix)
- `pip` (Python package installer)
- For the avatar GUI: a display server (X11 / Wayland / Windows / macOS)
- No external API keys or cloud accounts required

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/BabaYaga0010/ai-behavior.git
cd ai-behavior
```

### 2. Create a virtual environment

```bash
# Linux / macOS
python -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install --upgrade pip
pip install psutil PySide6 rich
```

### 4. Verify the installation

```bash
# Compile-check all Python files
python -m compileall -q shadow/

# Run the import smoke test
PYTHONPATH=shadow python shadow/tests/test_core_modules.py

# Expected: 10 passed, 0 failed
```

---

## Configuration

Shadow is configured through code constants and CLI commands — no `.env` file is
required for basic operation.

| Setting | Location | Default | Notes |
|---------|----------|---------|-------|
| CPU spike threshold | `shadow/modules/behavior_module.py` | `50.0` | Percent above which an alert fires |
| Monitoring interval | `shadow/modules/behavior_module.py` | `2` | Seconds between polls |
| Event log path | `shadow/modules/file_module.py` | `shadow_events.jsonl` | JSON-lines persistence file |
| Avatar size | `shadow/avatar/ui.py` | 320px height | Scaled from `avatar.png` |

To customize, edit the relevant constant in the source file and restart.

---

## Usage

### Terminal CLI

From the project root:

```bash
python shadow/main.py
```

Available commands:

| Command | Description |
|---------|-------------|
| `monitor start` | Start CPU-spike monitoring in a background thread |
| `monitor stop` | Stop the monitoring thread |
| `process list` | Show top running processes (PID, name, CPU%, memory) |
| `network list` | Show active inet network connections |
| `events` | Print all captured events from the in-memory store |
| `help` | List all available commands |
| `exit` | Stop monitoring and quit the CLI |

Example session:

```
Shadow Core v0.6
Type 'monitor start', 'monitor stop', 'events', or 'exit'
Shadow > monitor start
CPU monitoring started.
Monitoring CPU usage... Press 'monitor stop' to stop.
Shadow > process list
┏━━━━━━━━┳━━━━━━━━┳━━━━━━━┳━━━━━━━━━━━━┓
┃ PID    ┃ Name   ┃ CPU % ┃ Memory (MB)┃
┡━━━━━━━━╇━━━━━━━━╇━━━━━━━╇━━━━━━━━━━━━┩
│ 1      │ systemd│ 0.5   │ 12.3       │
└────────┴────────┴───────┴────────────┘
Shadow > events
[ALERT] High CPU usage detected: stress (PID 1234) CPU=95.0%
Shadow > exit
CPU monitoring stopped.
```

### Avatar UI (standalone)

```bash
cd shadow/avatar
python ui.py
```

Features:
- Frameless, transparent background, always-on-top
- Drag to move, snap to screen edge on release
- `Ctrl+Shift+S` — toggle click-through mode
- `Ctrl+Shift+Q` — close

---

## CI/CD Pipeline

Every push and pull request to `main` runs on GitHub Actions across **Python 3.10, 3.11, and 3.12**:

| Job | Steps |
|-----|-------|
| `lint-and-test` | Checkout → Set up Python → Install `flake8`/`pycodestyle` → flake8 lint (E9, F63, F7, F82) → `compileall` syntax check → Import smoke test |

The pipeline validates:
- No syntax errors or undefined names in `shadow/`
- All modules import cleanly
- Code complexity stays within limits

View results: [Actions tab](https://github.com/BabaYaga0010/ai-behavior/actions)

---

## Roadmap

See [PHASES.txt](PHASES.txt) for the full roadmap.

| Phase | Status | Focus |
|-------|--------|-------|
| PHASE 0 — Foundation | ✅ Complete | Modular structure, ShadowCore, EventBus, BehaviorModule, CPU spike detection, CLI, Avatar UI |
| PHASE 1 — Detection Engine Stabilization | 🚧 In Progress | Standardized event schema, multi-signal detection, alert suppression, severity system |
| PHASE 2 — Risk & Correlation Layer | 📋 Planned | Risk scoring engine, event correlation, escalation logic |

---

## Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for:

- Fork / branch / commit / PR workflow
- Local checks (compile, lint, import smoke test)
- Conventional commit prefixes (`fix:`, `feat:`, `docs:`, `chore:`, `refactor:`, `test:`)
- Code style guidelines (4-space indent, double quotes, type hints)

All contributors are expected to follow the [Code of Conduct](CODE_OF_CONDUCT.md).

---

## Code of Conduct

This project adheres to the [Contributor Covenant v2.1](CODE_OF_CONDUCT.md).
Please read it before contributing.

---

## Security Policy

Please do **not** open public GitHub issues for security vulnerabilities. See
[SECURITY.md](SECURITY.md) for private vulnerability reporting instructions.

We follow coordinated disclosure best practices and will credit reporters who
wish to be publicly acknowledged.

---

## License

MIT License — see [LICENSE](LICENSE).

---

## Support

- **Issues**: Use the [issue templates](.github/ISSUE_TEMPLATE/) for bug reports
  and feature requests
- **Pull requests**: Use the [PR template](.github/pull_request_template.md)
- **Security**: Contact the maintainer directly (see SECURITY.md)

---

*Built with Python, PySide6, and psutil. Designed for privacy-first, offline
behavioral monitoring.*
