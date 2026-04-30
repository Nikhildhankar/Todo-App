"""Main entry point for the Todo App"""

from todo import TodoList


def display_menu() -> None:
    """Display the main menu"""
    print("\n" + "="*40)
    print("       TODO APP MENU")
    print("="*40)
    print("1. Add a new todo")
    print("2. View all todos")
    print("3. View pending todos")
    print("4. View completed todos")
    print("5. Mark todo as complete")
    print("6. Remove a todo")
    print("7. Clear completed todos")
    print("8. Exit")
    print("="*40)


def display_todos(todos: list, title: str = "Todos") -> None:
    """Display a list of todos"""
    print(f"\n--- {title} ---")
    if not todos:
        print("No todos found.")
    else:
        for idx, todo in enumerate(todos, 1):
            status = "✓" if todo.completed else "○"
            print(f"{idx}. [{status}] {todo.title}")
            if todo.description:
                print(f"   Description: {todo.description}")


def main() -> None:
    """Main application loop"""
    todo_list = TodoList()
    
    # Add sample todos
    todo_list.add_todo("Learn Python", "Complete Python basics course")
    todo_list.add_todo("Build a project", "Create a todo app")
    todo_list.add_todo("Write documentation")

    while True:
        display_menu()
        choice = input("\nEnter your choice (1-8): ").strip()

        if choice == "1":
            title = input("Enter todo title: ").strip()
            description = input("Enter description (optional): ").strip()
            todo_list.add_todo(title, description)
            print(f"✓ Todo '{title}' added successfully!")

        elif choice == "2":
            display_todos(todo_list.get_all_todos(), "All Todos")

        elif choice == "3":
            display_todos(todo_list.get_pending_todos(), "Pending Todos")

        elif choice == "4":
            display_todos(todo_list.get_completed_todos(), "Completed Todos")

        elif choice == "5":
            display_todos(todo_list.get_pending_todos(), "Pending Todos")
            try:
                index = int(input("Enter todo number to complete: ")) - 1
                if todo_list.complete_todo(index):
                    print("✓ Todo marked as completed!")
                else:
                    print("✗ Invalid todo number.")
            except ValueError:
                print("✗ Please enter a valid number.")

        elif choice == "6":
            display_todos(todo_list.get_all_todos(), "All Todos")
            try:
                index = int(input("Enter todo number to remove: ")) - 1
                if todo_list.remove_todo(index):
                    print("✓ Todo removed successfully!")
                else:
                    print("✗ Invalid todo number.")
            except ValueError:
                print("✗ Please enter a valid number.")

        elif choice == "7":
            cleared = todo_list.clear_completed()
            print(f"✓ Cleared {cleared} completed todos!")

        elif choice == "8":
            print("\nThank you for using Todo App! Goodbye! 👋")
            break

        else:
            print("✗ Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
