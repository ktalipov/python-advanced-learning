"""A static method is a function defined in a class with @staticmethod.

Python passes neither the instance (self) nor the class (cls) automatically.
Book.years_since(book1.year) takes only the publication year, 1943,
and subtracts it from the current year.
"""

from datetime import date


class Book:
    """Represent a book by its title and publication year."""

    def __init__(self, title, year) -> None:
        """Store the book's title and publication year."""
        self.title = title
        self.year = year

    @staticmethod
    def years_since(year: int) -> int:
        """Return the difference between the current year and the given year."""
        return date.today().year - year


book1 = Book("The Little Prince", 1943)
print(Book.years_since(book1.year))
