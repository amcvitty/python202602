# Q7: Rate Limiter Decorator
#
# Task: Implement a decorator factory `rate_limit` that restricts how many
# times a decorated function can be called within a rolling time window.
#
# If the function is called more times than allowed within the window,
# raise a RuntimeError with a descriptive message.
#
# Usage:
#   @rate_limit(max_calls=3, window_seconds=60)
#   def my_func():
#       return "ok"
#
# Hint: You may find a list or collections.deque useful for storing recent
# call timestamps.  Before checking the limit, remove any timestamps that
# are older than window_seconds.
#
# Decorator reminder:
#
#   def my_decorator(func):
#       def wrapper(*args, **kwargs):
#           # pre-call logic
#           result = func(*args, **kwargs)
#           # post-call logic
#           return result
#       return wrapper
#
#   @my_decorator
#   def my_function():
#       print("Hello!")


import time
from collections import deque


def rate_limit(max_calls: int, window_seconds: int = 60):
    """
    Decorator factory.
    Returns a decorator that allows at most `max_calls` calls to the
    wrapped function within any rolling `window_seconds`-second window.
    Raises RuntimeError if the limit is exceeded.
    """

    def decorator(func):
        # Initialise a structure to track recent calls
        call_times = deque()

        def wrapper(*args, **kwargs):
            current_time = time.time()

            while call_times and call_times[0] < current_time - window_seconds:
                call_times.popleft()

            if len(call_times) >= max_calls:
                raise RuntimeError(
                    f"Rate limit exceeded: {max_calls} calls per {window_seconds} seconds"
                )

            call_times.append(current_time)
            return func(*args, **kwargs)

        return wrapper

    return decorator
