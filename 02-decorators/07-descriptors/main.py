"""A descriptor is an object that controls how Python accesses an attribute.

Product uses a Positive descriptor for price. Assigning 100 to product1.price
calls __set__, which checks the value and stores it in product1.__dict__.
Reading product1.price calls __get__, which returns 100. Assigning -1 raises
ValueError and leaves the stored price unchanged.
"""


class Positive:
    """Manage a numeric attribute that must be greater than zero."""

    def __init__(self, name):
        """Store the key used in each instance's attribute dictionary."""
        self.name = name

    def __get__(self, obj, owner):
        """Return the value stored on this instance."""
        return obj.__dict__[self.name]

    def __set__(self, obj, value):
        """Store the value on the instance or raise ValueError if it is zero or negative."""
        if value <= 0:
            raise ValueError(f"{self.name} must be great than zero")
        obj.__dict__[self.name] = value


class Product:
    """Represent a product whose price must be positive."""

    price = Positive("price")


product1 = Product()
product1.price = 100
print(product1.price)
product1.price = -1
