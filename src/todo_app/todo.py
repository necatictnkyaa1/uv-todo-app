"""Todo item sınıfı ve yönetimi"""

from datetime import datetime
from typing import List, Optional
from dataclasses import dataclass
from enum import Enum


class TodoStatus(Enum):
    PENDING = "pending"
    COMPLETED = "completed"


@dataclass
class Todo:
    id: int
    title: str
    description: str = ""
    status: TodoStatus = TodoStatus.PENDING
    created_at: datetime = None
    completed_at: Optional[datetime] = None

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now()

    def complete(self):
        """Todo'yu tamamlandı olarak işaretle"""
        self.status = TodoStatus.COMPLETED
        self.completed_at = datetime.now()

    def uncomplete(self):
        """Todo'yu beklemede olarak işaretle"""
        self.status = TodoStatus.PENDING
        self.completed_at = None


class TodoManager:
    def __init__(self):
        self.todos: List[Todo] = []
        self.next_id = 1

    def add_todo(self, title: str, description: str = "") -> Todo:
        """Yeni todo ekle"""
        todo = Todo(id=self.next_id, title=title, description=description)
        self.todos.append(todo)
        self.next_id += 1
        return todo

    def get_todo(self, todo_id: int) -> Optional[Todo]:
        """ID'ye göre todo bul"""
        return next((todo for todo in self.todos if todo.id == todo_id), None)

    def get_all_todos(self) -> List[Todo]:
        """Tüm todo'ları getir"""
        return self.todos.copy()

    def get_pending_todos(self) -> List[Todo]:
        """Bekleyen todo'ları getir"""
        return [todo for todo in self.todos if todo.status == TodoStatus.PENDING]

    def get_completed_todos(self) -> List[Todo]:
        """Tamamlanan todo'ları getir"""
        return [todo for todo in self.todos if todo.status == TodoStatus.COMPLETED]

    def complete_todo(self, todo_id: int) -> bool:
        """Todo'yu tamamla"""
        todo = self.get_todo(todo_id)
        if todo:
            todo.complete()
            return True
        return False

    def uncomplete_todo(self, todo_id: int) -> bool:
        """Todo'yu geri al"""
        todo = self.get_todo(todo_id)
        if todo:
            todo.uncomplete()
            return True
        return False

    def delete_todo(self, todo_id: int) -> bool:
        """Todo'yu sil"""
        todo = self.get_todo(todo_id)
        if todo:
            self.todos.remove(todo)
            return True
        return False

    def update_todo(
        self, todo_id: int, title: str = None, description: str = None
    ) -> bool:
        """Todo'yu güncelle"""
        todo = self.get_todo(todo_id)
        if todo:
            if title is not None:
                todo.title = title
            if description is not None:
                todo.description = description
            return True
        return False
