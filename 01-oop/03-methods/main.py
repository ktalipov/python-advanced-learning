"""An instance method is a function defined in a class that acts on an instance.

task1.set_info() stores the given text in task1.title. Then task1.get_info()
returns that title so print() can display it.
"""


class Task:
    """Store a task title and provide methods to set and read it."""

    done: bool
    title: str

    def set_info(self, text: str) -> None:
        """Set the title of this task."""
        self.title = text

    def get_info(self) -> str:
        """Return the task's title.

        Raises:
            AttributeError: If the title has not been set.
        """
        return self.title


task1 = Task()
task1.set_info("Learn Class and Objects in Python")
print(task1.get_info())
