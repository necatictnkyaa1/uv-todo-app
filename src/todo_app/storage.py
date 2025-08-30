"""Todo verilerini kaydetme ve yükleme"""

import json
from pathlib import Path
from typing import List
from datetime import datetime

from todo import Todo, TodoManager, TodoStatus


class TodoStorage:
    def __init__(self, file_path: str = "todos.json"):
        self.file_path = Path(file_path)

    def save_todos(self, todo_manager: TodoManager):
        """Todo'ları dosyaya kaydet"""
        todos_data = []
        for todo in todo_manager.todos:
            todo_dict = {
                "id": todo.id,
                "title": todo.title,
                "description": todo.description,
                "status": todo.status.value,
                "created_at": todo.created_at.isoformat(),
                "completed_at": (
                    todo.completed_at.isoformat() if todo.completed_at else None
                ),
            }
            todos_data.append(todo_dict)

        with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump(
                {"todos": todos_data, "next_id": todo_manager.next_id},
                f,
                indent=2,
                ensure_ascii=False,
            )

    def load_todos(self, todo_manager: TodoManager):
        """Dosyadan todo'ları yükle"""
        if not self.file_path.exists():
            return

        try:
            with open(self.file_path, "r", encoding="utf-8") as f:
                data = json.load(f)

            todo_manager.todos.clear()
            todo_manager.next_id = data.get("next_id", 1)

            for todo_data in data.get("todos", []):
                todo = Todo(
                    id=todo_data["id"],
                    title=todo_data["title"],
                    description=todo_data["description"],
                    status=TodoStatus(todo_data["status"]),
                    created_at=datetime.fromisoformat(todo_data["created_at"]),
                    completed_at=(
                        datetime.fromisoformat(todo_data["completed_at"])
                        if todo_data["completed_at"]
                        else None
                    ),
                )
                todo_manager.todos.append(todo)

        except (json.JSONDecodeError, KeyError, ValueError) as e:
            print(f"Dosya yükleme hatası: {e}")
