import sys
from services.task_services import (
    add_task,
    list_tasks,
    delete_task,
    update_task,
    mark_task,
)


def handle_add_command(args: list) -> None:
    """Handles the 'add' command to add a new task."""
    if not args:
        print("Task description is required")
        return
    description = " ".join(args)
    add_task(description)


def handle_list_command(args: list) -> None:
    """Handles the 'list' command to display tasks."""
    if not args:
        list_tasks()
        return
    status_filter = args[0].lower()
    if status_filter not in ["todo", "in-progress", "done"]:
        print("Invalid status filter. Use 'todo', 'in-progress', or 'done'.")
        return
    list_tasks(status_filter=status_filter)


def handle_delete_command(args: list) -> None:
    """Handles the 'delete' command to remove a task by ID."""
    if not args:
        print("Task ID is required for deletion")
        return
    try:
        task_id = int(args[0])
        delete_task(task_id)
    except ValueError:
        print("Invalid task ID. Please provide a numeric value.")


def handle_update_command(args: list) -> None:
    """Handles the 'update' command to update a task."""
    if len(args) < 2:
        print("Task ID and new task description are required for updating")
        return
    try:
        task_id = int(args[0])
        new_description = " ".join(args[1:])
        update_task(task_id, new_description)
    except ValueError:
        print("Invalid task ID. Please provide a numeric value.")


def handle_mark_command(args: list) -> None:
    """Handles the 'mark' command to update a task's status."""
    if len(args) < 2:
        print("Task ID and new status are required for marking")
        return
    try:
        task_id = int(args[0])
        new_status = args[1].lower()
        if new_status not in ["todo", "in-progress", "done"]:
            print("Invalid status. Use 'todo', 'in-progress', or 'done'.")
            return
        mark_task(task_id, new_status)
    except ValueError:
        print("Invalid task ID. Please provide a numeric value.")


COMMANDS = {
    "add": handle_add_command,
    "list": handle_list_command,
    "delete": handle_delete_command,
    "update": handle_update_command,
    "mark": handle_mark_command,
}


def main():
    """Main function to parse command-line arguments and execute commands."""
    if len(sys.argv) < 2:
        print("No command provided")
        return

    command = sys.argv[1].lower()
    args = sys.argv[2:]

    handler = COMMANDS.get(command)
    handler(args)


if __name__ == "__main__":
    main()
