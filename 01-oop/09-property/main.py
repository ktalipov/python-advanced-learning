"""A property is an attribute whose value is provided by a method.

The @property decorator lets you write rect.area without parentheses.
Each time you read rect.area, Python calls the area method to multiply
the current width by the current height. For a 9 by 7 rectangle, the result is 63.
"""


class Rectangle:
    """Represent a rectangle by its width and height."""

    def __init__(self, width: float, height: float) -> None:
        """Set the rectangle's dimensions."""
        self.width = width
        self.height = height

    @property
    def area(self):
        """Return the rectangle's area as a read-only property."""
        return self.width * self.height


rect = Rectangle(9, 7)

print(rect.width)
print(rect.height)
print(rect.area)
