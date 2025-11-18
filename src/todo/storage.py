import json
from pathlib import Path
from typing import List
from .models import Task

TASKS_FILE = Path(__file__).parent / "tasks.json"

def load_tasks() -> List[dict]:
    if not TASKS_FILE.exists():
        return []

    try:
        with open(TASKS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []


def save_tasks(tasks: List[dict]) -> None:
    with open(TASKS_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2, ensure_ascii=False)
    