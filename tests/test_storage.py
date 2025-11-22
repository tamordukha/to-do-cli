import json
from todo.storage import save_tasks, load_tasks
from todo import storage

def test_save_and_load_tasks(tmp_path, monkeypatch):
    test_file = tmp_path / "tasks.json"

    monkeypatch.setattr(storage, "TASKS_FILE", test_file)

    tasks = [
        {"id": "1", "title": "Test", "created_at": "2024", "done_at": None, "status": "open"}
    ]

    save_tasks(tasks)
    loaded = load_tasks()

    assert loaded == tasks
