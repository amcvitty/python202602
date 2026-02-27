import unittest
import sys
from pathlib import Path
import time

# Add src directory to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from q7 import rate_limit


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
