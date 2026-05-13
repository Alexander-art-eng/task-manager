from cli.command_handler import (
    handle_add_command,
    handle_list_command,
    handle_delete_command,
    handle_update_command,
    handle_mark_command,
)

COMMANDS = {
    "add": handle_add_command,
    "list": handle_list_command,
    "delete": handle_delete_command,
    "update": handle_update_command,
    "mark": handle_mark_command,
}
