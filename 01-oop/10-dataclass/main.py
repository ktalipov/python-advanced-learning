"""A dataclass is a class whose @dataclass decorator generates methods from its fields.

For Task, @dataclass generates __init__, __repr__, and __eq__. Setting
order=True also lets you compare tasks with operators such as < and >.

The two tasks have the same title and defaults, but each gets its own
creation time. If the timestamps differ, task1 == task2 returns False.
The generated representation and comparisons both omit secret_key.
"""

from dataclasses import dataclass, field
from datetime import datetime


@dataclass(order=True)
class Task:
    """Represent a task with a title, secret key, priority, status, and creation time."""

    title: str
    secret_key: str = field(repr=False, compare=False)
    priority: int = 3
    done: bool = False
    created_at: datetime | None = None

    def __post_init__(self):
        """Set the creation time after initialization if none was supplied."""
        if self.created_at is None:
            self.created_at = datetime.now()


task1 = Task("Learn Inheritance", "Secret key")
task2 = Task("Learn Inheritance", "Secret key")

print(task1)
print(task2)
print(task1 == task2)
