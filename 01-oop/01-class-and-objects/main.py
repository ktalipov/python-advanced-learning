"""A class defines a type of object. An instance is an object of that type.

Each call to User() creates a separate instance. Assigning a name to
user_john leaves user_bob.name unchanged, so the program prints Bob and John.
"""


class User:
    """Represent one user with a name, age, and email address."""

    name: str
    age: int
    email: str


# Create two independent instances of the User class.
user_bob = User()
user_john = User()

# Assign attributes to the first instance.
user_bob.name = "Bob"
user_bob.age = 23
user_bob.email = "bob@email.com"

# Assign attributes to the second instance.
user_john.name = "John"
user_john.age = 26
user_john.email = "john@email.com"

# Access instance attributes using dot notation.
print(user_bob.name)
print(user_john.name)
