"""Create a Rectangle class with a property that calculates its area.

Description:
    Define a Rectangle class with two instance attributes: width and height.
    Use @property to define an area property that returns the product of
    the rectangle's width and height.

Input:
    Set the width and height of several rectangles directly in the code.

Output:
    Print the dimensions and area of each rectangle.

Constraints:
    Use only basic Python features to define the class and its property.

Examples:
    Input: width=5, height=3
    Output: Rectangle 5x3, area: 15

    Input: width=7, height=4
    Output: Rectangle 7x4, area: 28
"""


# Solution


class Rectangle:
    def __init__(self, width: float, height: float) -> None:
        self.width = width
        self.height = height

    @property
    def area(self) -> float:
        return self.width * self.height

    def __str__(self) -> str:
        return f"Rectangle {self.width}x{self.height}, area: {self.area}"


rect1 = Rectangle(5, 3)
print(rect1)

rect2 = Rectangle(7, 4)
print(rect2)
