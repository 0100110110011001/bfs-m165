"""Aufgabe 5.1 - Klasse Power."""

from datetime import datetime

import psutil


class Power:
    def __init__(
        self,
        cpu: float | None = None,
        ram_total: int | None = None,
        ram_used: int | None = None,
        timestamp: datetime | None = None,
    ) -> None:
        if cpu is None and ram_total is None and ram_used is None and timestamp is None:
            memory = psutil.virtual_memory()
            self.cpu = psutil.cpu_percent(interval=1)
            self.ram_total = memory.total
            self.ram_used = memory.used
            self.timestamp = datetime.now()
        else:
            self.cpu = cpu
            self.ram_total = ram_total
            self.ram_used = ram_used
            self.timestamp = timestamp

    def to_dict(self) -> dict:
        return {
            "cpu": self.cpu,
            "ram_total": self.ram_total,
            "ram_used": self.ram_used,
            "timestamp": self.timestamp,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Power":
        return cls(
            cpu=data["cpu"],
            ram_total=data["ram_total"],
            ram_used=data["ram_used"],
            timestamp=data["timestamp"],
        )


if __name__ == "__main__":
    snapshot = Power()
    print(snapshot.to_dict())
