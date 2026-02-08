# Quickstart Guide: Todo App Phase I

## Running the Application

1. Save the code as `todo.py`
2. Run with Python: `python todo.py`

## User Interaction

### Main Menu Options
- **Option 1**: Add a new task
  - Enter task description when prompted
  - Task will be added to the list with [ ] status

- **Option 2**: View all tasks
  - Displays all tasks with their ID numbers and status indicators
  - [ ] = incomplete, [x] = complete

- **Option 3**: Mark a task as complete
  - Enter the task number to mark complete
  - Task status will change to [x]

- **Option 4**: Delete a task
  - Enter the task number to delete
  - Task will be removed from the list

- **Option 5**: Exit the application
  - Safely closes the application

## Error Handling

- Invalid menu choices will show an error message and return to the main menu
- Invalid task numbers will show an error message and return to the main menu
- Empty task lists will show appropriate messages when attempting to view/complete/delete

## Example Session

```
Welcome to the Todo App!
1. Add Task
2. View Tasks
3. Mark Complete
4. Delete Task
5. Exit
Choose an option: 1
Enter task description: Buy groceries
Task added successfully!

Choose an option: 2
Tasks:
1. [ ] Buy groceries

Choose an option: 3
Enter task number to mark complete: 1
Task marked as complete!

Choose an option: 2
Tasks:
1. [x] Buy groceries

Choose an option: 5
Goodbye!
```