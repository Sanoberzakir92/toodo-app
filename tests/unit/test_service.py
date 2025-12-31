import pytest
from services import TodoService
from models import Task

def test_add_task():
    service = TodoService()
    task = service.add_task("Test Task", "Test Description")
    assert task.id == 1
    assert task.title == "Test Task"
    assert task.description == "Test Description"
    assert not task.is_completed

def test_list_tasks_empty():
    service = TodoService()
    assert service.list_tasks() == []

def test_list_tasks_with_data():
    service = TodoService()
    service.add_task("T1")
    service.add_task("T2")
    tasks = service.list_tasks()
    assert len(tasks) == 2
    assert tasks[0].title == "T1"
    assert tasks[1].id == 2

def test_update_task():
    service = TodoService()
    service.add_task("Old Title")
    service.update_task(1, title="New Title", description="New Desc")
    task = service.list_tasks()[0]
    assert task.title == "New Title"
    assert task.description == "New Desc"

def test_toggle_complete():
    service = TodoService()
    service.add_task("Test")
    service.toggle_complete(1)
    assert service.list_tasks()[0].is_completed
    service.toggle_complete(1)
    assert not service.list_tasks()[0].is_completed

def test_delete_task():
    service = TodoService()
    service.add_task("Delete Me")
    service.delete_task(1)
    assert len(service.list_tasks()) == 0

def test_invalid_id_raises():
    service = TodoService()
    with pytest.raises(ValueError):
        service.update_task(99, title="Fail")
