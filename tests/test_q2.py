import unittest
import sys
from pathlib import Path

# Add src directory to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from q2 import make_counter, increment_global
import q2


class TestScope(unittest.TestCase):
    def test_counter_starts_at_one(self):
        counter = make_counter()
        self.assertEqual(counter(), 1)

    def test_counter_increments(self):
        counter = make_counter()
        counter()
        counter()
        self.assertEqual(counter(), 3)

    def test_counters_are_independent(self):
        c1 = make_counter()
        c2 = make_counter()
        c1()
        c1()
        self.assertEqual(c1(), 3)
        self.assertEqual(c2(), 1)

    def test_increment_global(self):
        q2._global_value = 0
        increment_global()
        self.assertEqual(q2._global_value, 1)
        increment_global()
        self.assertEqual(q2._global_value, 2)


if __name__ == "__main__":
    unittest.main()
