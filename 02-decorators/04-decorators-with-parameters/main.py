"""A decorator factory takes arguments and returns a decorator.

Writing @repeat(3) above hello is equivalent to writing hello = repeat(3)(hello)
after defining hello. Here, repeat(3) returns a decorator that wraps hello.
Each time you call hello(), the wrapper calls the original function three
times, printing "Hello, world!" on three separate lines.
"""


def repeat(times: int):
    """Return a decorator that repeats each call the specified number of times."""

    def decorator(func):
        """Wrap func so that each call runs it repeatedly."""

        def wrapper(*args, **kwargs):
            """Call func the specified number of times with the same arguments."""
            for _ in range(times):
                func(*args, **kwargs)
        return wrapper
    return decorator

@repeat(3)
def hello():
    """Print a greeting."""
    print("Hello, world!")

hello()
