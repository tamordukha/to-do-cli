from todo.models import Task

def test_task_creation():
    t = Task(
        id="123",
        title="Test",
        created_at="2024-01-01 12:00:00",
        done_at=None,
        status="open"
    )

    assert t.id == "123"
    assert t.title == "Test"
    assert t.status == "open"
    assert t.done_at is None
