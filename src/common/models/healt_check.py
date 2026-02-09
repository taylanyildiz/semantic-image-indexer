from typing import Optional, Any
from datetime import datetime


class HealthCheck:
    def __init__(self, *, status: bool, data: Optional[Any]):
        self.status = status
        self.data = data
        self.date = datetime.now()

    def __str__(self) -> str:
        return f"Status: {self.status} Data: {self.data} Date: {self.date}"
