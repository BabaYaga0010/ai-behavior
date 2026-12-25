import psutil


class NetworkModule:

    @staticmethod
    def list_connections(limit=15):
        connections = []

        for conn in psutil.net_connections(kind='inet'):
            if conn.raddr:
                connections.append({
                    "pid": conn.pid,
                    "local": f"{conn.laddr.ip}:{conn.laddr.port}",
                    "remote": f"{conn.raddr.ip}:{conn.raddr.port}",
                    "status": conn.status
                })

        return connections[:limit]
