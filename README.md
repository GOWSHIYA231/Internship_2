# CLI Todo Manager

## 1. Project Overview

**CLI Todo Manager** is a beginner-friendly Python command-line application built as part of **Day 6 of the 54-Day Developer Internship (Week 1: Developer Foundations)**. It lets users add, view, complete, and delete daily tasks directly from the terminal while saving all tasks permanently in a local JSON file (`tasks.json`).

---

## 2. Problem Statement

Managing daily tasks from memory or temporary notes makes it easy to forget pending work, especially when working inside a terminal environment. A lightweight command-line tool that saves tasks to disk solves this problem without requiring heavy software, databases, or external dependencies.

---

## 3. Project Objectives

- Build a clean, menu-driven command-line interface (CLI) in Python.
- Support core CRUD-style task operations: adding, viewing, completing, and deleting tasks.
- Persist task data across program restarts using JSON file storage (`tasks.json`).
- Handle invalid inputs, empty lists, and missing or invalid JSON files safely without crashing.
- Practice fundamental Python programming concepts in a well-structured codebase.

---

## 4. Features

- **Main Menu Loop**: Continuously displays a numbered menu until the user selects Exit.
- **Add Task**: Prompts for a task title, rejects empty titles, assigns a unique numeric ID, sets completion status to `False`, and saves to `tasks.json`.
- **View Tasks**: Displays each task's ID, title, and status (`PENDING` or `COMPLETED`), or shows a helpful message when no tasks exist.
- **Mark Task as Completed**: Lists existing tasks, accepts a numeric task ID, validates it, updates its status to `True`, and saves changes.
- **Delete Task**: Lists existing tasks, accepts a numeric task ID, verifies it exists, removes the task, and saves changes.
- **Safe Exit**: Displays a goodbye message and terminates cleanly.
- **Error & Recovery Handling**: Handles non-numeric IDs, unknown IDs, invalid menu choices, missing `tasks.json`, empty `tasks.json`, and invalid JSON safely.

---

## 5. Technologies Used

- **Python 3** (standard library only: `json` and `os`)
- **JSON** for local persistent data storage
- **Terminal / Command Prompt** for user interaction

---

## 6. Python Concepts Applied

- **Variables**: Storing user menu choices, task titles, task IDs, and file paths.
- **Data Types**: Using strings (`title`), integers (`id`), booleans (`completed`), lists (`tasks`), and dictionaries (individual task records).
- **Lists**: Maintaining the collection of all task dictionaries in memory.
- **Dictionaries**: Representing each task with `"id"`, `"title"`, and `"completed"` keys.
- **Functions**: Separating responsibilities into `load_tasks()`, `save_tasks()`, `add_task()`, `view_tasks()`, `complete_task()`, `delete_task()`, `main()`, and focused helper functions.
- **Loops**: Using a `while True` loop for the main menu and `for` loops to display tasks and search by ID.
- **Conditional Statements**: Using `if`, `elif`, and `else` for menu routing and input validation.
- **Exception Handling**: Using `try-except` blocks to catch `ValueError`, `json.JSONDecodeError`, and `OSError`.
- **File Handling**: Reading from and writing to `tasks.json` with `open()` and UTF-8 encoding.
- **JSON Serialization**: Using `json.loads()` and `json.dump()` to convert between Python data structures and JSON text.

---

## 7. Project Folder Structure

```text
week 1-day 6/
├── todo.py        # Main CLI Todo Manager application
├── tasks.json     # Persistent JSON file storing saved tasks
└── README.md      # Project documentation
```

---

## 8. Prerequisites

- **Python 3** installed on your system (verified with `python --version`).
- No third-party packages or virtual environment required.

---

## 9. How to Run the Project

1. Open your Terminal or Command Prompt.
2. Navigate to the project folder containing `todo.py`.
3. Run the application:

```bash
python todo.py
```

---

## 10. How to Use the Application

When the program starts, choose an option by typing its number (`1`–`5`) and pressing **Enter**:

1. **Add Task (`1`)**: Enter a non-empty task description when prompted.
2. **View Tasks (`2`)**: See all saved tasks with their ID and `PENDING` / `COMPLETED` status.
3. **Mark Task as Completed (`3`)**: Review the displayed task list and enter the ID of the task you finished.
4. **Delete Task (`4`)**: Review the displayed task list and enter the ID of the task you want to remove.
5. **Exit (`5`)**: Close the program safely. All changes have already been saved automatically.

---

## 11. Sample Terminal Output

```text
================================
       CLI TODO MANAGER
================================

1. Add Task
2. View Tasks
3. Mark Task as Completed
4. Delete Task
5. Exit

Enter your choice: 1

--- ADD NEW TASK ---
Enter task title: Learn Python

Success: Task 'Learn Python' added with ID 1.

================================
       CLI TODO MANAGER
================================

1. Add Task
2. View Tasks
3. Mark Task as Completed
4. Delete Task
5. Exit

Enter your choice: 2

--- YOUR TASKS ---

ID: 1
Task: Learn Python
Status: PENDING

================================
       CLI TODO MANAGER
================================

1. Add Task
2. View Tasks
3. Mark Task as Completed
4. Delete Task
5. Exit

Enter your choice: 3

--- YOUR TASKS ---

ID: 1
Task: Learn Python
Status: PENDING

Enter the ID of the task to mark as completed: 1

Success: Task 1 ('Learn Python') marked as COMPLETED.

================================
       CLI TODO MANAGER
================================

1. Add Task
2. View Tasks
3. Mark Task as Completed
4. Delete Task
5. Exit

Enter your choice: 5

Thank you for using CLI Todo Manager. Goodbye!
```

---

## 12. Data Storage Explanation

All tasks are stored in **`tasks.json`** inside the same folder as `todo.py`.

Each task is stored as a JSON object inside a JSON array, for example:

```json
[
    {
        "id": 1,
        "title": "Learn Python",
        "completed": false
    },
    {
        "id": 2,
        "title": "Complete internship work",
        "completed": true
    }
]
```

- When `todo.py` starts, `load_tasks()` reads `tasks.json` into a Python list of dictionaries.
- If `tasks.json` is missing, `load_tasks()` automatically creates a new file containing `[]`.
- If `tasks.json` is empty or contains invalid JSON, the program displays a warning/notice and safely starts with an empty list `[]` instead of crashing.
- Whenever a task is added, marked as completed, or deleted, `save_tasks()` immediately writes the updated list back to `tasks.json` so your tasks remain available when you reopen the program.

---

## 13. Future Improvements

- Add due dates or priority levels (Low, Medium, High) to tasks.
- Add filtering options to view only `PENDING` or only `COMPLETED` tasks.
- Allow editing the title of an existing task.
- Add a search option to find tasks by keyword.
- Add confirmation prompts before deleting a task.
