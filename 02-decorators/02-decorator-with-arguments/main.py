"""A decorator can wrap a function that takes arguments.

Here, @log replaces add with a wrapper that collects positional arguments
in args and keyword arguments in kwargs. When you call add(10, 43), the
wrapper logs the call, forwards both numbers to the original add function
using func(*args, **kwargs), and returns the sum, 53.
"""


def log(func):
    """Return a wrapper that logs the function name and arguments on each call."""

    def wrapper(*args, **kwargs):
        """Log the call, forward all arguments, and return the original result."""
        print(f"Start function: {func.__name__} with arguments: {args}, {kwargs}")
        result = func(*args, **kwargs)
        return result
    return wrapper


@log
def add(a: float, b: float) -> float:
    """Return the sum of two numbers."""
    return a + b


x = add(10, 43)
print(x)
