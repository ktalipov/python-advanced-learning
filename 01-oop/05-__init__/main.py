"""__init__ is a method Python calls to set up a newly created instance.

When you create note1, Python passes the new note to __init__ as self.
The method stores the two arguments as note1.title and note1.description.
If you omit the description, it defaults to an empty string.
"""


class Note:
    """Represent a note with a title and an optional description."""

    def __init__(self, title: str, description = "") -> None:
        """Set the title and description of this note."""
        self.title = title
        self.description = description

note1 = Note("Note #1", "That's my note")
print(note1.title)
print(note1.description)
