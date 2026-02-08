#!/usr/bin/env python3
"""
Todo App Phase I - A pure in-memory Python console-based Todo app
"""
import os
import sys
import signal


# In-memory task storage
tasks = []
next_task_id = 1


def get_next_task_id():
    """Get the next available task ID."""
    global next_task_id
    current_id = next_task_id
    next_task_id += 1
    return current_id


def add_task(description):
    """Add a new task with the given description."""
    global tasks
    new_task = {
        "id": get_next_task_id(),
        "description": description,
        "completed": False
    }
    tasks.append(new_task)
    print(f"Task '{description}' added successfully!")


def view_tasks():
    """Display all tasks with their status indicators."""
    global tasks

    if not tasks:
        print("No tasks found.")
        return

    print("\nTasks:")
    for task in tasks:
        status = "[x]" if task["completed"] else "[ ]"
        print(f"{task['id']}. {status} {task['description']}")


def mark_complete(task_id):
    """Mark a task as complete by its ID."""
    global tasks

    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            print(f"Task '{task['description']}' marked as complete!")
            return True

    print(f"No task found with ID {task_id}")
    return False


def mark_incomplete(task_id):
    """Mark a task as incomplete by its ID."""
    global tasks

    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = False
            print(f"Task '{task['description']}' marked as incomplete!")
            return True

    print(f"No task found with ID {task_id}")
    return False


def delete_task(task_id):
    """Delete a task by its ID."""
    global tasks

    for i, task in enumerate(tasks):
        if task["id"] == task_id:
            deleted_task = tasks.pop(i)
            print(f"Task '{deleted_task['description']}' deleted successfully!")
            return True

    print(f"No task found with ID {task_id}")
    return False


def clear_screen():
    """Clear the console screen."""
    os.system('cls' if os.name == 'nt' else 'clear')


def signal_handler(sig, frame):
    """Handle Ctrl+C gracefully."""
    print("\n\nGoodbye!")
    sys.exit(0)


def main():
    """Main function to run the Todo application."""
    # Set up signal handler for graceful exit on Ctrl+C
    signal.signal(signal.SIGINT, signal_handler)

    print("Welcome to the Todo App!")
    print("This is a simple console-based Todo List Manager.")

    # Placeholder for main application logic
    while True:
        print("\n1. Add Task")
        print("2. View Tasks")
        print("3. Mark Complete")
        print("4. Delete Task")
        print("5. Exit")

        try:
            choice = input("\nChoose an option: ").strip()

            # Validate that choice is numeric
            if not choice.isdigit():
                print("Invalid option. Please enter a number between 1-5.")
                continue

            choice = int(choice)
        except (ValueError, TypeError):
            print("Invalid option. Please enter a number between 1-5.")
            continue

        if choice == 1:
            description = input("Enter task description: ").strip()
            if description:
                add_task(description)
            else:
                print("Task description cannot be empty.")
        elif choice == 2:
            view_tasks()
        elif choice == 3:
            if not tasks:
                print("No tasks available to mark complete.")
            else:
                try:
                    task_id = int(input("Enter task number to mark complete: "))
                    # Validate that the task ID exists
                    task_exists = any(task["id"] == task_id for task in tasks)
                    if not task_exists:
                        print(f"No task found with ID {task_id}")
                    else:
                        mark_complete(task_id)
                except ValueError:
                    print("Please enter a valid number.")
        elif choice == 4:
            if not tasks:
                print("No tasks available to delete.")
            else:
                try:
                    task_id = int(input("Enter task number to delete: "))
                    # Validate that the task ID exists
                    task_exists = any(task["id"] == task_id for task in tasks)
                    if not task_exists:
                        print(f"No task found with ID {task_id}")
                    else:
                        delete_task(task_id)
                except ValueError:
                    print("Please enter a valid number.")
        elif choice == 5:
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please enter a number between 1-5.")

        # Pause to let user see the result before clearing screen
        input("\nPress Enter to continue...")
        clear_screen()

if __name__ == "__main__":
    main()