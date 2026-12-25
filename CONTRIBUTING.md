# Contributing to AI-Behavior

Thanks for your interest in improving **AI-Behavior** ("Shadow") — a local AI-driven
behavioral monitoring engine with a reactive avatar interface.

This project follows standard GitHub workflow practices. Please read this short
guide before opening issues or pull requests.

---

## How to contribute

1. **Fork the repo** and create your branch from `main`.
2. **Create a descriptive branch name**, e.g. `fix/router-dead-code` or `feature/network-metrics`.
3. **Make small, focused commits** — one logical change per commit.
4. **Run the checks locally** before pushing (see "Local checks" below).
5. **Open a pull request** against `main` and describe what changed and why.

---

## Local checks

```bash
# Compile-check all Python files
python -m compileall -q shadow/

# Lint
pip install flake8
flake8 shadow/ --count --select=E9,F63,F7,F82 --show-source --statistics

# Import smoke test
PYTHONPATH=shadow python -c "
from core.event_bus import EventBus
from core.shadow_core import ShadowCore
from core.router import Router
from core.formatter import EventFormatter
print('imports OK')
"
```

---

## Commit style

Use conventional commit prefixes where helpful:

| Prefix | Use for |
|--------|---------|
| `fix:` | Bug fixes |
| `feat:` | New features |
| `docs:` | Documentation-only changes |
| `chore:` | Maintenance / tooling |
| `refactor:` | Code restructuring without behavior change |
| `test:` | Adding or fixing tests |

Example: `fix: remove unreachable return in router.monitor_stop`

---

## Code style

- Python 3.10+
- 4-space indentation
- Double quotes for strings
- Type hints on public functions where practical
- Keep modules small and single-purpose

---

## Reporting issues

Use the issue templates. Include:

- Python version and OS
- Steps to reproduce
- Expected vs actual behavior
- Any error output

Security issues: **do not** open public issues for vulnerabilities. Contact the maintainer directly.

---

## License

By contributing, you agree your contributions are licensed under the MIT License.
