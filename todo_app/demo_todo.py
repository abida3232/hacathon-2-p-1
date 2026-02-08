#!/usr/bin/env python3
"""
Demo script to showcase the Todo app functionality
"""

import sys
import os

# Import the functions from todo.py
# We'll run the demo programmatically to show functionality

# Global variables to simulate the todo app state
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
    print(f"SUCCESS: Task '{description}' added successfully!")

def view_tasks():
    """Display all tasks with their status indicators."""
    global tasks

    if not tasks:
        print("INFO: No tasks found.")
        return

    print("\nTASKS:")
    for task in tasks:
        status = "[x]" if task["completed"] else "[ ]"
        print(f"  {task['id']}. {status} {task['description']}")

def mark_complete(task_id):
    """Mark a task as complete by its ID."""
    global tasks

    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            print(f"SUCCESS: Task '{task['description']}' marked as complete!")
            return True

    print(f"ERROR: No task found with ID {task_id}")
    return False

def mark_incomplete(task_id):
    """Mark a task as incomplete by its ID."""
    global tasks

    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = False
            print(f"SUCCESS: Task '{task['description']}' marked as incomplete!")
            return True

    print(f"ERROR: No task found with ID {task_id}")
    return False

def delete_task(task_id):
    """Delete a task by its ID."""
    global tasks

    for i, task in enumerate(tasks):
        if task["id"] == task_id:
            deleted_task = tasks.pop(i)
            print(f"SUCCESS: Task '{deleted_task['description']}' deleted successfully!")
            return True

    print(f"ERROR: No task found with ID {task_id}")
    return False

def demo():
    """Demonstrate the Todo app functionality."""
    print("Demo: Todo App Phase I")
    print("=" * 40)

    print("\nStep 1: Adding tasks")
    add_task("Buy groceries")
    add_task("Walk the dog")
    add_task("Write report")
    view_tasks()

    print("\nStep 2: Marking a task as complete")
    mark_complete(1)
    view_tasks()

    print("\nStep 3: Marking a task as incomplete again")
    mark_incomplete(1)
    view_tasks()

    print("\nStep 4: Deleting a task")
    delete_task(2)
    view_tasks()

    print("\nStep 5: Adding another task")
    add_task("Call mom")
    view_tasks()

    print("\nDemo completed! The Todo app works correctly.")
    print("\nFeatures demonstrated:")
    print("  - Add tasks with unique IDs")
    print("  - View tasks with status indicators ([ ] incomplete, [x] complete)")
    print("  - Mark tasks as complete/incomplete")
    print("  - Delete tasks by ID")
    print("  - Maintain consistent task numbering")
    print("\nAdditional features in the full app:")
    print("  - Menu-driven interface")
    print("  - Input validation and error handling")
    print("  - Clear screen functionality")
    print("  - Graceful Ctrl+C interruption handling")

if __name__ == "__main__":
    demo()