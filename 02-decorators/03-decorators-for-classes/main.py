"""A class decorator is a callable that takes a class and can modify or replace it.

Writing @add_repr above User is equivalent to calling User = add_repr(User)
after the class definition. Here, add_repr adds a __repr__ method and returns
the same class. Since User has no custom __str__, print(user1) uses __repr__
to display the class name and the instance attributes.
"""


def add_repr(cls):
    """Add a __repr__ method to the given class and return the class."""

    def __repr__(self):
        """Return the class name followed by the instance's attribute dictionary."""
        return f"{cls.__name__}[{self.__dict__}]"

    cls.__repr__ = __repr__

    return cls


@add_repr
class User:
    """Represent a user with a name and an age."""

    def __init__(self, name: str, age: int) -> None:
        """Store the user's name and age."""
        self.name = name
        self.age = age


user1 = User("Steve", 25)

print(user1)
