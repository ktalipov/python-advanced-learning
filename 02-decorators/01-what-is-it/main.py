"""A function decorator takes a function and returns a function in its place.

Using @log_decorator is equivalent to writing say_hello = log_decorator(say_hello)
after defining say_hello. Calling say_hello() then runs the wrapper, which
prints a message before and after calling the original function.
"""


def log_decorator(func):
    """Wrap func with messages that mark the start and end of each call."""

    def wrapper():
        """Print a start message, call func, then print an end message."""
        print("Start func.")
        func()
        print("End func.")
    return wrapper


@log_decorator
def say_hello():
    """Print a greeting."""
    print("Hello!")


say_hello()
