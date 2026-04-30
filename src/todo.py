"""Core todo functionality"""

from datetime import datetime
from typing import List, Optional


class Todo:
    """Represents a single todo item"""

    def __init__(self, title: str, description: str = ""):
        self.title = title
        self.description = description
        self.completed = False
        self.created_at = datetime.now()
        self.completed_at: Optional[datetime] = None

    def complete(self) -> None:
        """Mark the todo as completed"""
        self.completed = True
        self.completed_at = datetime.now()

    def incomplete(self) -> None:
        """Mark the todo as incomplete"""
        self.completed = False
        self.completed_at = None

    def __str__(self) -> str:
        status = "✓" if self.completed else "○"
        return f"[{status}] {self.title}"

    def __repr__(self) -> str:
        return f"Todo(title='{self.title}', completed={self.completed})"


class TodoList:
    """Manages a list of todos"""

    def __init__(self):
        self.todos: List[Todo] = []

    def add_todo(self, title: str, description: str = "") -> Todo:
        """Add a new todo to the list"""
        todo = Todo(title, description)
        self.todos.append(todo)
        return todo

    def remove_todo(self, index: int) -> bool:
        """Remove a todo by index"""
        if 0 <= index < len(self.todos):
            self.todos.pop(index)
            return True
        return False

    def complete_todo(self, index: int) -> bool:
        """Mark a todo as completed"""
        if 0 <= index < len(self.todos):
            self.todos[index].complete()
            return True
        return False

    def get_pending_todos(self) -> List[Todo]:
        """Get all pending todos"""
        return [todo for todo in self.todos if not todo.completed]

    def get_completed_todos(self) -> List[Todo]:
        """Get all completed todos"""
        return [todo for todo in self.todos if todo.completed]

    def get_all_todos(self) -> List[Todo]:
        """Get all todos"""
        return self.todos.copy()

    def clear_completed(self) -> int:
        """Remove all completed todos"""
        initial_count = len(self.todos)
        self.todos = self.get_pending_todos()
        return initial_count - len(self.todos)
