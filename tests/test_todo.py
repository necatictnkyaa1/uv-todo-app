"""Todo testleri"""

import pytest
from datetime import datetime

from src.todo_app.todo import Todo, TodoManager, TodoStatus


def test_todo_creation():
    """Todo oluşturma testi"""
    todo = Todo(id=1, title="Test Todo", description="Test açıklaması")

    assert todo.id == 1
    assert todo.title == "Test Todo"
    assert todo.description == "Test açıklaması"
    assert todo.status == TodoStatus.PENDING
    assert isinstance(todo.created_at, datetime)
    assert todo.completed_at is None


def test_todo_complete():
    """Todo tamamlama testi"""
    todo = Todo(id=1, title="Test Todo")
    todo.complete()

    assert todo.status == TodoStatus.COMPLETED
    assert isinstance(todo.completed_at, datetime)


def test_todo_manager_add():
    """TodoManager ekleme testi"""
    manager = TodoManager()
    todo = manager.add_todo("Test Todo", "Test açıklaması")

    assert len(manager.todos) == 1
    assert todo.id == 1
    assert todo.title == "Test Todo"


def test_todo_manager_complete():
    """TodoManager tamamlama testi"""
    manager = TodoManager()
    todo = manager.add_todo("Test Todo")

    result = manager.complete_todo(todo.id)
    assert result is True
    assert todo.status == TodoStatus.COMPLETED


def test_todo_manager_delete():
    """TodoManager silme testi"""
    manager = TodoManager()
    todo = manager.add_todo("Test Todo")

    result = manager.delete_todo(todo.id)
    assert result is True
    assert len(manager.todos) == 0
