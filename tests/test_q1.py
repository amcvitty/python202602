import unittest
import sys
from pathlib import Path

# Add src directory to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from q1 import summarise, format_record


class TestArgsKwargs(unittest.TestCase):
    def test_summarise_basic(self):
        self.assertEqual(summarise(1, 2, 3), (6, 3))

    def test_summarise_empty(self):
        self.assertEqual(summarise(), (0, 0))

    def test_summarise_single(self):
        self.assertEqual(summarise(5), (5, 1))

    def test_summarise_floats(self):
        total, count = summarise(1.5, 2.5)
        self.assertAlmostEqual(total, 4.0)
        self.assertEqual(count, 2)

    def test_format_record_basic(self):
        result = format_record("alice", age=30, city="London")
        self.assertIn("Name: alice", result)
        self.assertIn("age=30", result)
        self.assertIn("city=London", result)

    def test_format_record_no_kwargs(self):
        result = format_record("bob")
        self.assertIn("Name: bob", result)

    def test_format_record_order(self):
        result = format_record("carol", x=1, y=2, z=3)
        self.assertLess(result.index("x=1"), result.index("y=2"))
        self.assertLess(result.index("y=2"), result.index("z=3"))


if __name__ == "__main__":
    unittest.main()
