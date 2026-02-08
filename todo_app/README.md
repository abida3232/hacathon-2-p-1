# Todo App Phase I

A pure in-memory Python console-based Todo app built as part of the Evolution of Todo hackathon.

## Features

- **Add Tasks**: Add new tasks with descriptions
- **View Tasks**: Display all tasks with status indicators ([ ] incomplete, [x] complete)
- **Mark Complete/Incomplete**: Toggle task completion status
- **Delete Tasks**: Remove tasks by ID
- **Menu Navigation**: Clear numbered menu options (1-5)
- **Error Handling**: Comprehensive validation for invalid inputs
- **Clear Screen**: Clear console between menu interactions
- **Ctrl+C Handling**: Graceful interruption handling

## Requirements

- Python 3.8+
- No external dependencies (uses only standard library)

## Usage

1. Run the application:
   ```bash
   python todo.py
   ```

2. Use the menu options:
   - 1: Add Task
   - 2: View Tasks
   - 3: Mark Complete
   - 4: Delete Task
   - 5: Exit

## Architecture

- **Storage**: In-memory list of dictionaries
- **IDs**: Auto-incrementing integers that don't reuse deleted IDs
- **Data Model**: Each task has id (int), description (str), completed (bool)
- **Structure**: Single file implementation (todo.py)

## Implementation Details

- Clean Python code following PEP 8 standards
- Robust error handling for all user inputs
- Beginner-friendly console interface
- All functionality contained in a single file