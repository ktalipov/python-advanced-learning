"""A method decorator is a callable that modifies or replaces a method
when the class is defined.

Here, @log_call replaces process with a wrapper. When you call s.process(10),
Python passes the instance s as the first argument, so args contains (s, 10).
The wrapper logs the call, forwards both arguments to the original method,
and returns 20.
"""


def log_call(fn):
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
