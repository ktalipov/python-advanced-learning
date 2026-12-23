"""Python's built-in attribute functions let you access attributes by name.

getattr(book, "title") reads the same value as book.title. Since the book
has no price yet, getattr(book, "price", 100) returns the default value
without creating the attribute.

setattr adds price with a value of 500, and delattr removes it. The three
hasattr checks return False, True, and False as the attribute comes and goes.
"""


class Book:
    """Represent a book with a title, an author, and a rating."""

    def __init__(self, title, author, rating):
        """Set the book's initial attributes."""
        self.title = title
        self.author = author
        self.rating = rating


book = Book("Clean Code", "Robert Martin", 5)

print(getattr(book, "title"))
print(getattr(book, "price", 100))
print(hasattr(book, "price"))

setattr(book, "price", 500)

print(hasattr(book, "price"))
print(getattr(book, "price"))

delattr(book, "price")

print(hasattr(book, "price"))
