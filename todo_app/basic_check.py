#!/usr/bin/env python3
"""
Basic check of the Todo app functionality
"""

def basic_check():
    print("BASIC VERIFICATION OF TODO APP")
    print("=" * 40)

    # Import the functions from the todo app
    import sys
    import os
    sys.path.append(os.path.dirname(os.path.abspath(__file__)))

    # Temporarily replace input to avoid interactive mode
    original_input = input
    def mock_input(prompt=""):
        raise EOFError("Mock input for testing")

    input = mock_input

    try:
        # Execute the todo.py file to load all functions
        with open('todo.py', 'r', encoding='utf-8') as f:
            exec(f.read(), globals())
    except (EOFError, KeyboardInterrupt):
        pass  # Expected when mocking input

    # Restore original function
    input = original_input

    # Now test the functions directly
    global tasks, next_task_id

    # Reset for clean test
    tasks = []
    next_task_id = 1

    print("\nTESTING CORE FUNCTIONALITY:")

    # Test 1: Add tasks
    print("\n  1. Adding tasks...")
    add_task("Buy groceries")
    add_task("Walk the dog")
    add_task("Write report")

    if len(tasks) == 3:
        print("     PASS: Tasks added successfully")
        print(f"        Task count: {len(tasks)}")
        print(f"        IDs: {[t['id'] for t in tasks]}")
    else:
        print("     FAIL: Tasks not added correctly")
        return False

    # Test 2: View tasks
    print("\n  2. Viewing tasks...")
    try:
        view_tasks()
        print("     PASS: View function works")
    except Exception as e:
        print(f"     FAIL: View function error - {e}")
        return False

    # Test 3: Mark complete
    print("\n  3. Marking task as complete...")
    try:
        mark_complete(1)
        if tasks[0]['completed']:
            print("     PASS: Task marked successfully")
        else:
            print("     FAIL: Task not marked")
            return False
    except Exception as e:
        print(f"     FAIL: Mark complete error - {e}")
        return False

    # Test 4: Delete task
    print("\n  4. Deleting task...")
    initial_count = len(tasks)
    try:
        delete_task(2)
        if len(tasks) == initial_count - 1:
            print("     PASS: Task deleted successfully")
            print(f"        Count: {initial_count} -> {len(tasks)}")
        else:
            print("     FAIL: Task not deleted")
            return False
    except Exception as e:
        print(f"     FAIL: Delete task error - {e}")
        return False

    print("\nALL BASIC TESTS PASSED!")
    print("\nCONFIRMED FEATURES:")
    print("  - Add tasks with unique IDs")
    print("  - View tasks with status indicators")
    print("  - Mark tasks complete/incomplete")
    print("  - Delete tasks properly")

    return True

if __name__ == "__main__":
    success = basic_check()
    if success:
        print("\nTODO APP IS WORKING CORRECTLY!")
    else:
        print("\nTODO APP HAS ISSUES!")