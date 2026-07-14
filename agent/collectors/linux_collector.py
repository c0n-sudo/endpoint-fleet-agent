import socket
import platform
import subprocess
import time

import psutil

from .base import BaseCollector , SystemReport


class LinuxCollector(BaseCollector):
    def collect(self) -> SystemReport:
        hostname = socket.gethostname()
        os_name = f"Linux {platform.release()}"
        cpu = psutil.cpu_percent(interval=1)
        ram = psutil.virtual_memory().percent
        disk = psutil.disk_usage("/").percent
        uptime = int(time.time() - psutil.boot_time())
        return {
            "hostname": hostname,
            "os": os_name,
            "cpu_percent": cpu,
            "ram_percent": ram,
            "disk_percent": disk,
            "uptime_seconds": uptime,
            "pending_updates": self._count_upgradable_packages(),
        }
    
    def _count_upgradable_packages(self):
        try:
            # Befehl als Liste statt als einzelner String übergeben, damit
            # subprocess.run() ohne shell=True auskommt - verhindert, dass
            # Sonderzeichen im Befehl als Shell-Kommandos interpretiert werden
            # (Shell Injection)
            result = subprocess.run(
                ["apt", "list", "--upgradable"],
                capture_output = True,
                text = True,
                timeout = 10,
            )
            lines = result.stdout.strip().split("\n")
            # apt list --upgradable druckt als erste Zeile immer eine 
            # Status-Meldung ("Auflistung ... Fertig"), keine echte
            # Paketzeile - deshalb -1. max(0, ...) verhindert eine negative
            # Zahl, falls keine Updates anstehen und die Ausgabe nur aus
            # dieser einen Statuszeile besteht.
            return max(0, len(lines) - 1)
        except Exception:
            return None