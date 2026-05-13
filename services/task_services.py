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
        return
    tasks_status = [task["status"] for task in tasks]
    if status_filter and status_filter not in tasks_status:
        print(f"No tasks found with status '{status_filter}'.")
        return
    if status_filter:
        tasks = [task for task in tasks if task["status"] == status_filter]

    for task in tasks:
        print(f"  - [{task['id']}] {task['description']} ({task['status']})")


def delete_task(task_id: int) -> None:
    """Deletes a task by its ID."""
    tasks = load_tasks()
    available_task_ids = [task["id"] for task in tasks]
    if task_id not in available_task_ids:
        print(f"Task with ID {task_id} not found.")
        return
    tasks = [task for task in tasks if task["id"] != task_id]
    save_tasks(tasks)
    print(f"Task with ID {task_id} has been deleted.")


def update_task(task_id: int, new_task: str) -> None:
    """Updates the description of a task by its ID."""
    tasks = load_tasks()
    for task in tasks:
        available_task_ids = [task["id"] for task in tasks]
        if task_id not in available_task_ids:
            print(f"Task with ID {task_id} not found.")
            return
        if task["id"] == task_id:
            task["description"] = new_task
            save_tasks(tasks)
            print(f"Task with ID {task_id} has been updated to '{new_task}'.")
            return


def mark_task(task_id: int, new_status: str) -> None:
    """Updates the status of a task by its ID."""
    tasks = load_tasks()
    for task in tasks:
        available_task_ids = [task["id"] for task in tasks]
        if task_id not in available_task_ids:
            print(f"Task with ID {task_id} not found.")
            return
        if task["id"] == task_id:
            task["status"] = new_status
            save_tasks(tasks)
            print(f"Task with ID {task_id} has been marked as '{new_status}'.")
            return
