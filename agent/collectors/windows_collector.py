import socket
import platform
import time

import psutil

# Optionaler Import: läuft wmi nicht, bleibt pending_updates leer statt
# ganze Programm zu blockieren
try:
    import wmi
except ImportError:
    wmi = None    

from .base import BaseCollector, SystemReport


class WindowsCollector(BaseCollector):
    def collect(self) -> SystemReport:
        hostname = socket.gethostname()
        os_name = f"Windows {platform.release()}"
        cpu = psutil.cpu_percent(interval=1)
        ram = psutil.virtual_memory().percent
        disk = psutil.disk_usage("C:\\").percent
        uptime = int(time.time() - psutil.boot_time())
        return {
            "hostname": hostname,
            "os": os_name,
            "cpu_percent": cpu,
            "ram_percent": ram,
            "disk_percent": disk,
            "uptime_seconds": uptime,
            "pending_updates": self._count_installed_hotfixes(),
        }
    

    # Nähert 'ausstehende Updates' über installierte Hotfixes an -
    # Win32_QuickFixEngineering zeigt nur, was schon installiert ist,
    # nicht was noch fehlt. F+r echte pending updates bräuchte man die 
    # Windows Update Agent API (deutlich komplexer, spätere Erweiterung).
    def _count_installed_hotfixes(self):
        if wmi is None:
            return None
        # Graceful Degradation: WMI-Zugriff kann aus vielen Gründen
        # scheitern (Rechte, Dienst nicht erreichbar). Statt das ganze
        # Programm abstürzen zu lassen, liefernn wir None - der Report
        # bleibt vollständig, nur dieses eine Feld fehlt-
        try:
            c = wmi.WMI()
            return len(c.Win32_QuickFixEngineering())
        except Exception:
            return None