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


import unittest


class TestRateLimit(unittest.TestCase):
    def test_calls_within_limit(self):
        @rate_limit(max_calls=3, window_seconds=60)
        def action():
            return "ok"

        for _ in range(3):
            self.assertEqual(action(), "ok")

    def test_exceeds_limit_raises(self):
        @rate_limit(max_calls=2, window_seconds=60)
        def action():
            return "ok"

        action()
        action()
        with self.assertRaises(RuntimeError):
            action()

    def test_each_decorated_function_has_own_counter(self):
        @rate_limit(max_calls=1, window_seconds=60)
        def a():
            return "a"

        @rate_limit(max_calls=1, window_seconds=60)
        def b():
            return "b"

        self.assertEqual(a(), "a")
        self.assertEqual(b(), "b")  # should not be affected by a()'s call

    def test_window_resets(self):
        """Calls older than the window should not count against the limit."""

        @rate_limit(max_calls=2, window_seconds=1)
        def action():
            return "ok"

        action()
        action()
        time.sleep(1.1)  # wait for the window to expire
        # these should now succeed because the old calls are outside the window
        self.assertEqual(action(), "ok")
        self.assertEqual(action(), "ok")


if __name__ == "__main__":
    unittest.main()
