import sys
from services.task_services import add_task


def handle_add_command(args):
    if not args:
        print("Task description is required")
        return
    description = "".join(args)
    add_task(description)


COMMANDS = {"add": handle_add_command}


def main():
    if len(sys.argv) < 2:
        print("No command provided")
        return

    command = sys.argv[1].lower()
    args = sys.argv[2]

    handler = COMMANDS.get(command)
    handler(args)


if __name__ == "__main__":
    main()
