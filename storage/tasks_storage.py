from pathlib import Path
import json

FILE_NAME = Path("tasks.json")


def load_tasks() -> list:
    if not FILE_NAME.exists():
        return []
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except Exception:
        print("Error loading tasks from file. Starting with an empty task list.")
        return []


def save_tasks(tasks: list) -> None:
    if not tasks:
        return
    try:
        with open(FILE_NAME, "w", encoding="utf-8") as file:
            json.dump(tasks, file, indent=4)
    except Exception as e:
        print(f"Error saving tasks to file: {e}")
