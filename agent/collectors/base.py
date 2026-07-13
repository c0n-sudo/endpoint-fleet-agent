from abc import ABC, abstractmethod
from typing import TypedDict, Optional


# Definiert das einheitliche Datenformat, das jeder Collector zurückgeben muss.
# egal ob Linux oder Windows dahintersteckt, agent.py  bekommt immer dieseleben Felder
class SystemReport(TypedDict): 
    hostname: str
    os: str
    cpu_percent: float
    ram_percent: float
    disk_percent: float
    uptime_seconds: int
    pending_updates: Optional[int]


# Strategy Pattern: erzwingt, dass jede Plattform-Implementierung (Linux,Windows)
# eine collect()-Methode hat. Python verweigert die Instanziierung einer Unterklasse,
# die collect() nicht implementiert - TypeError statt eines stillen Bugs zur Laufzeit.
class BaseCollector(ABC): 
    @abstractmethod
    def collect(self) -> SystemReport:
        raise NotImplementedError