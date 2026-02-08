#!/usr/bin/env python3
"""
Functional test to verify the todo app works as expected
"""

# Test the actual todo.py file by importing and checking functionality
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Temporarily replace input/print functions to avoid interactive mode
original_input = input
original_print = print

def mock_input(prompt=""):
    raise EOFError("Mock input for testing")

def silent_print(*args, **kwargs):
    # Only print our test results
    if args and isinstance(args[0], str) and any(marker in args[0] for marker in ['TEST:', 'SUCCESS:', 'ERROR:']):
        print(*args, **kwargs)

input = mock_input
print = silent_print

try:
    # Execute the todo.py file to load all functions
    with open('todo.py', 'r', encoding='utf-8') as f:
        exec(f.read())
except (EOFError, KeyboardInterrupt):
    pass  # Expected when mocking input
except Exception as e:
    print(f"ERROR: Failed to load todo.py: {e}")

# Restore original functions
input = original_input
print = original_print

def functional_test():
    """Test all functions from the todo.py file directly."""
    global tasks, next_task_id

    # Reset globals for clean test
    tasks = []
    next_task_id = 1

    print("TEST: Starting functional test of todo.py...")

    # Test 1: Add tasks
    print("TEST: Adding tasks...")
    add_task("First task")
    add_task("Second task")
    add_task("Third task")

    if len(tasks) == 3:
        print("SUCCESS: All tasks added correctly")
    else:
        print("ERROR: Tasks not added correctly")
        return False

    # Test 2: Check task IDs
    expected_ids = [1, 2, 3]
    actual_ids = [task['id'] for task in tasks]
    if actual_ids == expected_ids:
        print("SUCCESS: Task IDs assigned correctly")
    else:
        print(f"ERROR: Expected IDs {expected_ids}, got {actual_ids}")
        return False

    # Test 3: Check completion status
    if all(not task['completed'] for task in tasks):
        print("SUCCESS: All tasks start as incomplete")
    else:
        print("ERROR: Tasks don't start as incomplete")
        return False

    # Test 4: Mark a task as complete
    mark_complete(2)
    if tasks[1]['completed']:  # Second task (index 1) should be complete
        print("SUCCESS: Task marked as complete")
    else:
        print("ERROR: Task not marked as complete")
        return False

    # Test 5: Mark a task as incomplete
    mark_incomplete(2)
    if not tasks[1]['completed']:  # Second task (index 1) should be incomplete again
        print("SUCCESS: Task marked as incomplete")
    else:
        print("ERROR: Task not marked as incomplete")
        return False

    # Test 6: Delete a task
    initial_count = len(tasks)
    delete_task(2)
    if len(tasks) == initial_count - 1:
        print("SUCCESS: Task deleted correctly")
    else:
        print("ERROR: Task not deleted correctly")
        return False

    # Test 7: Verify remaining tasks still have correct IDs
    remaining_ids = [task['id'] for task in tasks]
    if 2 not in remaining_ids:  # Task ID 2 should be gone
        print("SUCCESS: Correct task deleted, IDs preserved")
    else:
        print("ERROR: Wrong task deleted")
        return False

    # Test 8: Add another task and verify ID continues correctly
    add_task("Fourth task")
    if tasks[-1]['id'] == 4:  # New task should get ID 4
        print("SUCCESS: New task gets next available ID")
    else:
        print("ERROR: New task doesn't get correct ID")
        return False

    print("SUCCESS: All functional tests passed!")
    return True

if __name__ == "__main__":
    functional_test()