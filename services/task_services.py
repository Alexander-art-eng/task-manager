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
