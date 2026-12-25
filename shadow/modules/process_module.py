import psutil
import time


class ProcessModule:

    @staticmethod
    def list_processes(limit=10):
        # Prime CPU measurement
        for proc in psutil.process_iter():
            try:
                proc.cpu_percent(interval=None)
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue

        time.sleep(0.5)  # short sampling window

        processes = []

        for proc in psutil.process_iter(['pid', 'name', 'memory_info']):
            try:
                cpu = proc.cpu_percent(interval=None)

                processes.append({
                    "pid": proc.info['pid'],
                    "name": proc.info['name'],
                    "cpu": round(cpu, 2),
                    "memory_mb": round(proc.info['memory_info'].rss / (1024 * 1024), 2)
                })

            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue

        processes = sorted(processes, key=lambda x: x["cpu"], reverse=True)

        return processes[:limit]
