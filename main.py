import sys
from cli.command_registry import COMMANDS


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
