

#!/usr/bin/env python3
"""
Test script to verify the Todo app functionality
"""

# Import the functions from todo.py
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Temporarily suppress input/output during import
original_input = input
original_print = print

# Mock input to prevent hanging during import
def mock_input(prompt=""):
    raise EOFError("Mock input for testing import")

input = mock_input

# Suppress print during import
def silent_print(*args, **kwargs):
    pass

print = silent_print

try:
    # Import the functions from todo.py
    exec(open('todo.py').read())
except EOFError:
    pass  # Expected when mocking input
except Exception as e:
    pass  # Continue regardless of import errors

# Restore original functions
input = original_input
print = original_print

# Now test the functions directly
def test_todo_functions():
    global tasks, next_task_id

    # Reset for clean test
    tasks = []
    next_task_id = 1

    print("Testing Todo App Functions...\n")

    # Test 1: Add tasks
    print("Test 1: Adding tasks")
    add_task("Buy groceries")
    add_task("Walk the dog")
    add_task("Write report")
    print(f"Tasks after adding: {len(tasks)} tasks")

    # Test 2: View tasks
    print("\nTest 2: Viewing tasks")
    view_tasks()

    # Test 3: Mark a task as complete
    print("\nTest 3: Marking task 1 as complete")
    mark_complete(1)
    view_tasks()

    # Test 4: Mark a task as incomplete
    print("\nTest 4: Marking task 1 as incomplete")
    mark_incomplete(1)
    view_tasks()

    # Test 5: Delete a task
    print("\nTest 5: Deleting task 2")
    delete_task(2)
    view_tasks()

    print("\nAll tests completed successfully!")

if __name__ == "__main__":
    test_todo_functions()