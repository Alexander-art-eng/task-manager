from pathlib import Path
import json, sys, time

TASKS_FILE = Path("tasks.json")

def load_tasks() -> list:
    """Load tasks from JSON file. Return empty list if file doesn't exist or is invalid."""
    if not TASKS_FILE.exists():
        return []
    try:
        with open(TASKS_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, IOError):
        print("Error: Could not read tasks from file. Returning empty list.")
        return []

def save_tasks(tasks_to_save: list) -> None:
    """Save the entire list of tasks to JSON file."""
    try:
        with open(TASKS_FILE, "w", encoding="utf-8") as file:
            json.dump(tasks_to_save, file, indent=2)
    except IOError:
        print("Error: Could not write tasks to file.")
        return

def find_task_by_id(tasks: list, task_id: int) -> dict | None:
    """Find a task by its ID."""
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None

def main():
    """Main function to run CLI"""

    if len(sys.argv) < 2:
        print("\nUsage: python task_cli.py <command> [arguments]")
        return

    tasks = load_tasks()
    print(f"\nLoaded {len(tasks)} tasks from {TASKS_FILE}")
    command = sys.argv[1].lower()
    print(f"Command received: {command}\n")

# ====================== ADD ======================
    if command == "add":
        if len(sys.argv) < 3:
            print("Usage: python task_cli.py add <description>\n")
            return
        description = " ".join(sys.argv[2:])
        print(f"Adding task with description: {description}")
        if tasks:
            new_id = max(task["id"] for task in tasks) + 1
        else:
            new_id = 1

        new_task = {
            "id": new_id,
            "description": description,
            "status": "todo",
            "createdAt": time.strftime("%Y-%m-%d %H:%M:%S"),
            "updatedAt": time.strftime("%Y-%m-%d %H:%M:%S")
        }
        tasks.append(new_task)
        save_tasks(tasks)
        print(f"Task added successfully (ID: {new_id})")

# ====================== LIST ======================
    elif command == "list":
        if not tasks:
            print("No tasks found.\n")
            return
        status_filter = None
        
        if len(sys.argv) > 2:
            status_filter = sys.argv[2]
        print("Lists of tasks:")
        for task in tasks:
            if status_filter:
                if status_filter != task["status"]:
                    continue
            
            print(f"  - [{task['id']}] {task['description']} ({task['status']})")

# ====================== UPDATE ======================
    elif command == "update":
        if len(sys.argv) < 4:
            print("Usage: python task_cli.py update <id> <new_description>\n")
            return
        try:
            task_id = int(sys.argv[2])
        except ValueError:
            print(f"Invalid task ID: {sys.argv[2]}. ID must be an integer.\n")
            return
        new_description = " ".join(sys.argv[3:])
        task = find_task_by_id(tasks, task_id)

        if not task:
            print(f"Task with ID {task_id} not found.\n")
            return
        task["description"] = new_description
        task["updatedAt"] = time.strftime("%Y-%m-%d %H:%M:%S")
        save_tasks(tasks)
        print(f"Task with ID {task_id} updated successfully.")

# ====================== DELETE ======================
    elif command == "delete":
        if len(sys.argv) < 3:
            print("Usage: python task_cli.py delete <id>\n")
        try: 
            task_id = int(sys.argv[2])
            task = find_task_by_id(tasks=tasks, task_id=task_id)

            if not task:
                print(f"Task with ID {task_id} not found.\n")
                return
            tasks.remove(task)
            save_tasks(tasks)
            print(f"Task with ID {task_id} deleted successfully.")
        except ValueError:
            print(f"Invalid task ID: {sys.argv[2]}. ID must be an integer.\n")
            return
# ====================== MARK STATUS ======================
    elif command in ["mark-in-progress", "mark-done"]:
        if len(sys.argv) < 3:
            print(f"Usage: python task_cli.py {command} <id>\n")
            return
        try:
            task_id =  int(sys.argv[2])
            task = find_task_by_id(tasks=tasks, task_id=task_id)
            if not task:
                print(f"Task with ID {task_id} not found.\n")
                return
            new_status = "in-progress" if command == "mark-in-progress" else "done"
            task["status"] = new_status
            task["updatedAt"] = time.strftime("%Y-%m-%d %H:%M:%S")
            save_tasks(tasks)
            print(f"Task with ID {task_id} marked as {new_status}.")
        except ValueError:
            print(f"Invalid task ID: {sys.argv[2]}. ID must be an integer.\n")
    else:
        print(f"Unknown command: {command}")
        print("Available commands: add, list, update, delete, mark-in-progress, mark-done\n")

if __name__ == "__main__":
    main()
