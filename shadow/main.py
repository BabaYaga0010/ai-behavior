from core.router import Router
from rich.console import Console
from rich.table import Table
from core.shadow_core import ShadowCore


console = Console()
core = ShadowCore()
router = Router(core)


def display_processes(processes):
    table = Table(title="Top Processes")

    table.add_column("PID", justify="right")
    table.add_column("Name")
    table.add_column("CPU %", justify="right")
    table.add_column("Memory (MB)", justify="right")

    for p in processes:
        table.add_row(
            str(p["pid"]),
            p["name"],
            str(p["cpu"]),
            str(p["memory_mb"])
        )

    console.print(table)

def display_network(connections):
    table = Table(title="Active Connections")

    table.add_column("PID", justify="right")
    table.add_column("Local")
    table.add_column("Remote")
    table.add_column("Status")

    for c in connections:
        table.add_row(
            str(c["pid"]),
            c["local"],
            c["remote"],
            c["status"]
        )

    console.print(table)


def main():
    core = ShadowCore()

    print("Shadow Core v0.6")
    print("Type 'monitor start', 'monitor stop', 'events', or 'exit'")

    while True:
        command = input("Shadow > ").strip()

        if command == "monitor start":
            core.start_behavior()

        elif command == "monitor stop":
            core.stop_behavior()

        elif command == "events":
            for e in core.events:
                print(e)


        elif command == "exit":
            core.stop_behavior()
            break

        else:
            print("Unknown command")


if __name__ == "__main__":
    main()