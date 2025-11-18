from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class Task:
    id: str
    title: str
    created_at: str
    done_at: Optional[str]
    status: str
