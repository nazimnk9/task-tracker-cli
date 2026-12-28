# Task Tracker CLI

A lightweight command-line application written in Python for managing daily tasks.

## Features

- Add new tasks with a title and priority level
- List all tasks with their completion status
- Mark tasks as completed by ID
- Delete tasks by ID
- Filter tasks by priority level (`low`, `medium`, `high`)

## Requirements

- Python 3.8 or higher

## Usage

Run the CLI interactively:

```bash
python cli.py
```

### Example Commands

1. **Add a task:** Enter `1` and provide a task title and priority (`low`, `medium`, `high`).
2. **List tasks:** Enter `2` to view all recorded tasks.
3. **Complete a task:** Enter `3` and provide the task ID.
4. **Delete a task:** Enter `4` and provide the task ID.
5. **Filter tasks by priority:** Enter `5` and provide `low`, `medium`, or `high`.
6. **Exit:** Enter `6` to quit the application.
