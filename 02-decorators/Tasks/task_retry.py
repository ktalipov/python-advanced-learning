"""Create a retry decorator that retries a function call after an exception.

Description:
    Define retry(times), where times is the maximum number of attempts,
    including the first call. Inside retry, define and return a decorator
    that takes the function to wrap.

Requirements:
    Return a wrapper that accepts *args and **kwargs and forwards them to
    the original function on every attempt. Number the attempts from 1
    through times and use a try-except block inside the loop.

    If the call succeeds, print a success message and return the result
    immediately. If it raises an exception, print the attempt number and
    the error message. Try again if any attempts remain. If all attempts
    fail, print a final message and stop.

Testing:
    Uncomment the unstable function, which should randomly raise a
    connection error. Apply @retry(3) and call unstable() to verify that
    it stops after the first success or three failed attempts.
"""

# Solution

import random

def retry(times: int):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for attemp in range(1, times+1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    print(f"Attempt {attemp} failed: {e}")
                    if attemp == times:
                        print("All attempts failed.")
        return wrapper
    return decorator

@retry(3)
def unstable():
    if random.random() < 0.7:
        raise ValueError("The random value was below 0.7.")
    print("unstable() completed successfully.")

unstable()
