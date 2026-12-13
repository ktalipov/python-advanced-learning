"""Magic methods are special methods that Python calls for common operations.

Their names start and end with double underscores. For example, len(list1)
calls __len__(), list1[0] calls __getitem__(0), and list1 == list2 uses
__eq__() to compare the items in order. Since ShoppingList defines no
__str__(), print(list1) uses the text returned by __repr__().
"""


class ShoppingList:
    """Represent an ordered list of items to buy."""

    def __init__(self, items: list[str]) -> None:
        """Store the supplied list of items."""
        self.items = items

    def __eq__(self, value: object) -> bool:
        """Check whether two shopping lists contain the same items in order."""
        if not isinstance(value, ShoppingList):
            return NotImplemented

        return self.items == value.items

    def __len__(self):
        """Return the number of items in the shopping list."""
        return len(self.items)

    def __getitem__(self, index: int):
        """Return the item at the given index."""
        return self.items[index]

    def __repr__(self) -> str:
        """Return the class name and the comma-separated items as text."""
        return f"ShoppingList(items={', '.join(self.items)})"


list1 = ShoppingList(["Apples", "Milk", "Orange juice"])
list2 = ShoppingList(["Tomatoes", "Bread", "Butter"])

print(list1)
print(list2)

print(len(list1))
print(len(list2))

print(list1 == list2)

print(list1[0])
print(list2[1])
