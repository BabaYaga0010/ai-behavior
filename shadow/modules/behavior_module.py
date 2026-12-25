import threading
import time
import psutil


class BehaviorModule:

    def __init__(self, event_bus, cpu_threshold=50.0, interval=2):
        self.event_bus = event_bus
        self.cpu_threshold = cpu_threshold
        self.interval = interval
        self.running = False
        self.thread = None

    def start(self):
        if self.running:
            print("CPU monitoring already running.")
            return

        self.running = True
        self.thread = threading.Thread(target=self._monitor_loop, daemon=True)
        self.thread.start()
        print("CPU monitoring started.")
        print("Monitoring CPU usage... Press 'monitor stop' to stop.")

    def stop(self):
        if not self.running:
            print("CPU monitoring is not running.")
            return

        self.running = False
        if self.thread:
            self.thread.join()

        print("CPU monitoring stopped.")

    def _monitor_loop(self):
        # Prime CPU measurements
        for proc in psutil.process_iter():
            try:
                proc.cpu_percent(None)
            except Exception:
                continue

        time.sleep(1)

        while self.running:
            for proc in psutil.process_iter(["pid", "name"]):
                try:
                    cpu = proc.cpu_percent(None)

                    if cpu > self.cpu_threshold:
                        self.event_bus.emit(
                            "cpu_spike",
                            {
                                "pid": proc.pid,
                                "process": proc.name(),
                                "cpu": cpu,
                            },
                        )

                except (psutil.NoSuchProcess,
                        psutil.AccessDenied,
                        psutil.ZombieProcess):
                    continue

            time.sleep(self.interval)