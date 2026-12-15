"""Create a Book class and print information about a book.

Description:
    Define a Book class with three attributes: title, author, and pages.
    Create an instance of Book and print its details.

Input:
    Set the book's title, author, and page count directly in the code.

Output:
    Print a single human-readable string containing all three details.

Constraints:
    Use only basic Python features to define the class.

Examples:
    Input: title="1984", author="George Orwell", pages=328
    Sample output: 1984 by George Orwell (328 pages)

    Input: title="Python Programming", author="John Smith", pages=450
    Sample output: Python Programming by John Smith (450 pages)
"""

# Solution

class Book:
    def __init__(self, title: str, author: str, pages: int) -> None:
        self.title = title
        self.author = author
        self.pages = pages

    def get_info(self) -> str:
        return f"{self.title} by {self.author} ({self.pages} pages)"

book1 = Book("1984", "George Orwell", 328)
book2 = Book("Python Programming", "John Smith", 450)

print(book1.get_info())
print(book2.get_info())
