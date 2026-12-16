"""Create a Product class and apply a percentage discount to its price.

Description:
    Define a Product class with three attributes: name, price, and category.
    Add an instance method called apply_discount that takes a discount
    percentage and updates the product's price.

Input:
    Set the product's name, price, category, and discount percentage
    directly in the code.

Output:
    Print the product's price before and after applying the discount.

Constraints:
    Use only basic Python features to define the class and its instance methods.

Examples:
    Input: name="Laptop", price=1000, category="Electronics", discount=10
    Output: Price before discount: 1000, price after discount: 900

    Input: name="Book", price=25, category="Education", discount=15
    Output: Price before discount: 25, price after discount: 21.25
"""

# Solution

from decimal import Decimal


class Product:
    def __init__(self, name: str, price: Decimal, category: str):
        self.name = name
        self.price = price
        self.category = category

    def apply_discount(self, discount: int) -> None:
        old_price = self.price
        self.price = old_price - old_price * (Decimal(discount) / 100)
        print(f"Price before discount: {old_price}, price after discount: {self.price}")


product1 = Product("Laptop", Decimal("1000"), "Electronics")
product1.apply_discount(10)
product2 = Product("Book", Decimal("25"), "Education")
product2.apply_discount(15)
