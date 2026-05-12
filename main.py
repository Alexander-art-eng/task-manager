import sys
from services.task_services import add_task, list_tasks


def handle_add_command(args):
    """Handles the 'add' command to add a new task."""
    if not args:
        print("Task description is required")
        return
    description = " ".join(args)
    add_task(description)


def handle_list_command(args):
    """Handles the 'list' command to display tasks."""
    if not args:
        list_tasks()
        return
    status_filter = args[0].lower()
    if status_filter not in ["todo", "in-progress", "done"]:
        print("Invalid status filter. Use 'todo', 'in-progress', or 'done'.")
        return
    list_tasks(status_filter=status_filter)


COMMANDS = {"add": handle_add_command, "list": handle_list_command}


def main():
    if len(sys.argv) < 2:
        print("No command provided")
        return

    command = sys.argv[1].lower()
    args = sys.argv[2:]

    handler = COMMANDS.get(command)
    handler(args)


if __name__ == "__main__":
    main()
