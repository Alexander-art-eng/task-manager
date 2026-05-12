from datetime import datetime


class Task:
    """Represents a task in the task tracker."""

    def __init__(self, ids, description, status="todo"):
        self.ids = ids
        self.description = description
        self.status = status
        self.created_at = datetime.now().isoformat()
        self.updated_at = datetime.now().isoformat()

    def to_dict(self) -> dict:
        """Converts the Task instance to a dictionary."""
        return {
            "id": self.ids,
            "description": self.description,
            "status": self.status,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
