"""Unit tests for todo functionality"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

import pytest
from todo import Todo, TodoList


class TestTodo:
    """Test cases for Todo class"""

    def test_todo_creation(self):
        """Test creating a new todo"""
        todo = Todo("Learn Python")
        assert todo.title == "Learn Python"
        assert todo.completed is False
        assert todo.created_at is not None

    def test_todo_with_description(self):
        """Test creating a todo with description"""
        todo = Todo("Learn Python", "Complete Python basics")
        assert todo.description == "Complete Python basics"

    def test_todo_complete(self):
        """Test completing a todo"""
        todo = Todo("Learn Python")
        todo.complete()
        assert todo.completed is True
        assert todo.completed_at is not None

    def test_todo_incomplete(self):
        """Test marking a todo as incomplete"""
        todo = Todo("Learn Python")
        todo.complete()
        todo.incomplete()
        assert todo.completed is False
        assert todo.completed_at is None

    def test_todo_string_representation(self):
        """Test todo string representation"""
        todo = Todo("Learn Python")
        assert "○" in str(todo)
        todo.complete()
        assert "✓" in str(todo)


class TestTodoList:
    """Test cases for TodoList class"""

    def test_todolist_creation(self):
        """Test creating a new todo list"""
        todo_list = TodoList()
        assert len(todo_list.todos) == 0

    def test_add_todo(self):
        """Test adding a todo"""
        todo_list = TodoList()
        todo = todo_list.add_todo("Learn Python")
        assert len(todo_list.todos) == 1
        assert todo.title == "Learn Python"

    def test_remove_todo(self):
        """Test removing a todo"""
        todo_list = TodoList()
        todo_list.add_todo("Learn Python")
        todo_list.add_todo("Build a project")
        assert len(todo_list.todos) == 2
        
        removed = todo_list.remove_todo(0)
        assert removed is True
        assert len(todo_list.todos) == 1

    def test_remove_invalid_todo(self):
        """Test removing an invalid todo index"""
        todo_list = TodoList()
        removed = todo_list.remove_todo(0)
        assert removed is False

    def test_complete_todo(self):
        """Test completing a todo"""
        todo_list = TodoList()
        todo_list.add_todo("Learn Python")
        completed = todo_list.complete_todo(0)
        assert completed is True
        assert todo_list.todos[0].completed is True

    def test_get_pending_todos(self):
        """Test getting pending todos"""
        todo_list = TodoList()
        todo_list.add_todo("Learn Python")
        todo_list.add_todo("Build a project")
        todo_list.complete_todo(0)
        
        pending = todo_list.get_pending_todos()
        assert len(pending) == 1
        assert pending[0].title == "Build a project"

    def test_get_completed_todos(self):
        """Test getting completed todos"""
        todo_list = TodoList()
        todo_list.add_todo("Learn Python")
        todo_list.add_todo("Build a project")
        todo_list.complete_todo(0)
        
        completed = todo_list.get_completed_todos()
        assert len(completed) == 1
        assert completed[0].title == "Learn Python"

    def test_clear_completed(self):
        """Test clearing completed todos"""
        todo_list = TodoList()
        todo_list.add_todo("Learn Python")
        todo_list.add_todo("Build a project")
        todo_list.complete_todo(0)
        
        cleared = todo_list.clear_completed()
        assert cleared == 1
        assert len(todo_list.todos) == 1
