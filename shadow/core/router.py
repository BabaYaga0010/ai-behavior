from modules.process_module import ProcessModule
from modules.network_module import NetworkModule
from modules.behavior_module import BehaviorModule


class Router:

    def __init__(self, core):
        self.core = core
        self.registry = {
            "process": ProcessModule(),
            "network": NetworkModule()
        }

    def handle(self, command: str):
        tokens = command.strip().lower().split()

        if not tokens:
            return {"error": "Empty command"}

        if tokens[0] == "help":
            return {
                "type": "help",
                "data": [
                    "process list  -> Show top running processes",
                    "network list  -> Show active network connections",
                    "monitor cpu   -> Continuous CPU monitoring",
                    "help          -> Show available commands",
                    "exit          -> Exit Shadow",
                    "monitor stop  -> Stop CPU monitoring"
                ]
            }

        module_name = tokens[0]

        # MONITOR commands operate on core.behavior, not a registry module
        if module_name == "monitor":
            if len(tokens) > 1 and tokens[1] == "cpu":
                self.core.start_behavior()
                return {"type": "monitor_start"}
            if len(tokens) > 1 and tokens[1] == "stop":
                self.core.stop_behavior()
                return {"type": "monitor_stop"}
            return {"error": "Unknown command"}

        if module_name not in self.registry:
            return {"error": "Unknown command"}

        module = self.registry[module_name]

        # PROCESS
        if module_name == "process" and len(tokens) > 1 and tokens[1] == "list":
            return {
                "type": "process_list",
                "data": module.list_processes()
            }

        # NETWORK
        if module_name == "network" and len(tokens) > 1 and tokens[1] == "list":
            return {
                "type": "network_list",
                "data": module.list_connections()
            }

        return {"error": "Unknown command"}
