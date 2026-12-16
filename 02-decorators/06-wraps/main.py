"""functools.wraps copies metadata from the original function to its wrapper,
including the function's name and docstring.

Here, @wraps(fn) gives the wrapper the same __name__ as Service.process.
As a result, print(s.process.__name__) displays "process". Without @wraps(fn),
it would display "wrapper".
"""

from functools import wraps

def log_call(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        print(f"[LOG] {fn.__qualname__} args={args} kwargs={kwargs}")
        return fn(*args, **kwargs)
    return wrapper

class Service:

    @log_call
    def process(self, x: float):
        return x * 2

s = Service()
s.process(10)

print(s.process.__name__)
