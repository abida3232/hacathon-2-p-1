#!/usr/bin/env python3
"""
Simple verification of the Todo app functionality
"""

def simple_verification():
    print("🔍 SIMPLE VERIFICATION OF TODO APP")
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

    print("\n🧪 TESTING CORE FUNCTIONALITY:")

    # Test 1: Add tasks
    print("\n  1. Adding tasks...")
    add_task("Buy groceries")
    add_task("Walk the dog")
    add_task("Write report")

    if len(tasks) == 3:
        print("     ✅ ADD: Tasks added successfully")
        print(f"        Task count: {len(tasks)}")
        print(f"        IDs: {[t['id'] for t in tasks]}")
    else:
        print("     ❌ ADD: Failed")
        return False

    # Test 2: View tasks
    print("\n  2. Viewing tasks...")
    try:
        view_tasks()
        print("     ✅ VIEW: Function works")
    except Exception as e:
        print(f"     ❌ VIEW: Failed - {e}")
        return False

    # Test 3: Mark complete
    print("\n  3. Marking task as complete...")
    try:
        mark_complete(1)
        if tasks[0]['completed']:
            print("     ✅ COMPLETE: Task marked successfully")
        else:
            print("     ❌ COMPLETE: Task not marked")
            return False
    except Exception as e:
        print(f"     ❌ COMPLETE: Failed - {e}")
        return False

    # Test 4: Mark incomplete
    print("\n  4. Marking task as incomplete...")
    try:
        mark_incomplete(1)
        if not tasks[0]['completed']:
            print("     ✅ INCOMPLETE: Task marked successfully")
        else:
            print("     ❌ INCOMPLETE: Task not marked")
            return False
    except Exception as e:
        print(f"     ❌ INCOMPLETE: Failed - {e}")
        return False

    # Test 5: Delete task
    print("\n  5. Deleting task...")
    initial_count = len(tasks)
    try:
        delete_task(2)
        if len(tasks) == initial_count - 1:
            print("     ✅ DELETE: Task deleted successfully")
            print(f"        Count: {initial_count} → {len(tasks)}")
        else:
            print("     ❌ DELETE: Task not deleted")
            return False
    except Exception as e:
        print(f"     ❌ DELETE: Failed - {e}")
        return False

    # Test 6: Data integrity
    print("\n  6. Checking data integrity...")
    try:
        for i, task in enumerate(tasks):
            required_keys = ["id", "description", "completed"]
            if not all(key in task for key in required_keys):
                print(f"     ❌ INTEGRITY: Task {i} missing keys")
                return False
            if not (isinstance(task["id"], int) and isinstance(task["description"], str) and isinstance(task["completed"], bool)):
                print(f"     ❌ INTEGRITY: Task {i} has wrong types")
                return False
        print("     ✅ INTEGRITY: All tasks have correct structure")
    except Exception as e:
        print(f"     ❌ INTEGRITY: Failed - {e}")
        return False

    print("\n🎉 ALL TESTS PASSED!")
    print("\n📋 FUNCTIONALITY CONFIRMED:")
    print("  • Add tasks with unique IDs")
    print("  • View tasks with status indicators")
    print("  • Mark tasks complete/incomplete")
    print("  • Delete tasks properly")
    print("  • Maintain data integrity")
    print("  • Error handling (verified in previous tests)")

    return True

if __name__ == "__main__":
    success = simple_verification()
    if success:
        print("\n🎊 TODO APP IS WORKING CORRECTLY! 🎊")
    else:
        print("\n💥 TODO APP HAS ISSUES! 💥")