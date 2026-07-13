from abc import ABC, abstractmethod
from typing import TypeDict, Optional

class SystemReport(TypedDict)@"
from abc import ABC, abstractmethod
from typing import TypedDict, Optional


class SystemReport(TypedDict):
    hostname: str
    os: str
    cpu_percent: float
    ram_percent: float
    disk_percent: float
    uptime_seconds: int
    pending_updates: Optional[int]


class BaseCollector(ABC):
    """Basis-Interface für alle plattformspezifischen Collectors (Strategy Pattern)."""

    @abstractmethod
    def collect(self) -> SystemReport:
        """Sammelt Systemdaten und gibt sie im einheitlichen Report-Format zurück."""
        raise NotImplementedError
