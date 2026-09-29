from datetime import datetime


class Task:
    def __init__(
            self,
            task_id,
            title,
            due_date,
            due_time,
            priority="Medium",
            completed=False
    ):

        self.task_id = task_id
        self.title = title
        self.due_date = due_date
        self.due_time = due_time
        self.priority = priority
        self.completed = completed

    def mark_completed(self):
        self.completed = True

    def to_dict(self):
        return {
            "task_id": self.task_id,
            "title": self.title,
            "due_date": self.due_date,
            "due_time": self.due_time,
            "priority": self.priority,
            "completed": self.completed
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            task_id=data["task_id"],
            title=data["title"],
            due_date=data["due_date"],
            due_time=data["due_time"],
            priority=data["priority"],
            completed=data["completed"]
        )

    def __str__(self):

        status = "✓" if self.completed else "✗"

        return (
            f"{self.title} | "
            f"{self.due_date} "
            f"{self.due_time} | "
            f"{self.priority} | "
            f"{status}"
        )