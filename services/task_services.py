from storage.tasks_storage import load_tasks, save_tasks
from models.task import Task
from utils.helpers import next_id


def add_task(description: str) -> None:
    """Adds a new task with the given description."""
    tasks = load_tasks()

    new_task = Task(
        ids=next_id(tasks=tasks),
        description=description,
    )
    tasks.append(new_task.to_dict())
    save_tasks(tasks)
    print(f"Task added: {new_task.description}")


def list_tasks(status_filter=None) -> None:
    """Lists all tasks, optionally filtered by status."""
    tasks = load_tasks()
    if not tasks:
        print("No tasks found.")
    if status_filter:
        tasks = [task for task in tasks if task["status"] == status_filter]

    for task in tasks:
        print(f"  - [{task['id']}] {task['description']} ({task['status']})")
