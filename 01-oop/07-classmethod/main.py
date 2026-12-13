"""A class method receives the class as its first argument, usually named cls.

The @classmethod decorator tells Python to pass User as cls when you call
User.total_users() or User.from_string(). The first method counts the users
in the shared list. The second creates a user from a string like "Alex, 29"
by calling cls(name, int(age)).
"""


class User:
    """Represent a user and keep a shared list of all users created."""

    users = []

    def __init__(self, name: str, age: int):
        """Store the user's name and age and add the user to the shared list."""
        self.name = name
        self.age = age
        self.users.append(self)

    @classmethod
    def from_string(cls, data: str):
        """Create a user from a name and age separated by a comma."""
        name, age = data.split(",")
        return cls(name, int(age))

    @classmethod
    def total_users(cls):
        """Return the number of users in the shared list."""
        return len(cls.users)



bob = User("Bob", 32)
sam = User("Sam", 20)

print(User.total_users())

alex = User.from_string("Alex, 29")
print(alex.name)
print(alex.age)
