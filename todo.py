"""
CLI Todo Manager
A beginner-friendly command-line application to manage daily tasks
with persistent JSON file storage.
"""

import json
import os

# Store tasks.json in the same folder as this script so it works reliably
# regardless of which directory the script is launched from.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TASKS_FILE = os.path.join(BASE_DIR, "tasks.json")


def load_tasks():
    """Load tasks from tasks.json, creating or recovering the file safely if needed."""
    # Automatically create tasks.json if it does not exist yet.
    if not os.path.exists(TASKS_FILE):
        save_tasks([])
        print("Notice: 'tasks.json' was not found. Created a new empty tasks file.")
        return []

    try:
        with open(TASKS_FILE, "r", encoding="utf-8-sig") as file:
            content = file.read().strip()

            # Handle an empty file safely instead of crashing on json.loads().
            if not content:
                print("Notice: 'tasks.json' is empty. Starting with an empty task list.")
                return []

            tasks = json.loads(content)

            # Ensure the loaded JSON data is a list of tasks.
            if not isinstance(tasks, list):
                print("Warning: 'tasks.json' format was invalid. Starting with an empty task list.")
                return []

            return tasks

    except json.JSONDecodeError:
        print("Warning: 'tasks.json' contains invalid JSON. Starting with an empty task list.")
        return []
    except OSError as error:
        print(f"Error reading '{TASKS_FILE}': {error}")
        return []


def save_tasks(tasks):
    """Save the list of task dictionaries to tasks.json in formatted JSON."""
    try:
        with open(TASKS_FILE, "w", encoding="utf-8") as file:
            json.dump(tasks, file, indent=4)
    except OSError as error:
        print(f"Error saving tasks to '{TASKS_FILE}': {error}")


def find_task_by_id(tasks, task_id):
    """Search for a task dictionary by its integer ID and return it, or None if not found."""
    for task in tasks:
        if task.get("id") == task_id:
            return task
    return None


def get_next_task_id(tasks):
    """Generate a unique integer ID for a new task."""
    if not tasks:
        return 1

    highest_id = 0
    for task in tasks:
        task_id = task.get("id", 0)
        if task_id > highest_id:
            highest_id = task_id
    return highest_id + 1


def get_task_id_from_user(prompt_message):
    """Prompt the user for a numeric task ID and validate the input."""
    user_input = input(prompt_message).strip()
    try:
        return int(user_input)
    except ValueError:
        print("\nError: Invalid task ID. Please enter a whole number.")
        return None


def add_task(tasks):
    """Prompt for a task title, create a new task, and save it to tasks.json."""
    print("\n--- ADD NEW TASK ---")
    title = input("Enter task title: ").strip()

    if not title:
        print("\nError: Task title cannot be empty.")
        return

    new_id = get_next_task_id(tasks)
    new_task = {
        "id": new_id,
        "title": title,
        "completed": False,
    }

    tasks.append(new_task)
    save_tasks(tasks)
    print(f"\nSuccess: Task '{title}' added with ID {new_id}.")


def view_tasks(tasks):
    """Display all tasks with their ID, title, and completion status."""
    print("\n--- YOUR TASKS ---")

    if not tasks:
        print("No tasks found. Your to-do list is currently empty.")
        return

    for task in tasks:
        status = "COMPLETED" if task.get("completed") else "PENDING"
        print(f"\nID: {task.get('id')}")
        print(f"Task: {task.get('title')}")
        print(f"Status: {status}")


def complete_task(tasks):
    """Display tasks, ask for a task ID, and mark that task as completed."""
    if not tasks:
        print("\nNo tasks available to mark as completed.")
        return

    view_tasks(tasks)
    task_id = get_task_id_from_user("\nEnter the ID of the task to mark as completed: ")
    if task_id is None:
        return

    task = find_task_by_id(tasks, task_id)
    if task is None:
        print(f"\nError: Task with ID {task_id} was not found.")
        return

    if task.get("completed"):
        print(f"\nNotice: Task {task_id} ('{task.get('title')}') is already completed.")
        return

    task["completed"] = True
    save_tasks(tasks)
    print(f"\nSuccess: Task {task_id} ('{task.get('title')}') marked as COMPLETED.")


def delete_task(tasks):
    """Display tasks, ask for a task ID, and remove that task from the list."""
    if not tasks:
        print("\nNo tasks available to delete.")
        return

    view_tasks(tasks)
    task_id = get_task_id_from_user("\nEnter the ID of the task to delete: ")
    if task_id is None:
        return

    task = find_task_by_id(tasks, task_id)
    if task is None:
        print(f"\nError: Task with ID {task_id} was not found.")
        return

    tasks.remove(task)
    save_tasks(tasks)
    print(f"\nSuccess: Task {task_id} ('{task.get('title')}') has been deleted.")


def main():
    """Run the main menu loop for the CLI Todo Manager."""
    tasks = load_tasks()

    while True:
        print("\n================================")
        print("       CLI TODO MANAGER")
        print("================================")
        print()
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task as Completed")
        print("4. Delete Task")
        print("5. Exit")
        print()

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("\nThank you for using CLI Todo Manager. Goodbye!")
            break
        else:
            print("\nError: Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
