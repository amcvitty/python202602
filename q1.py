# Q1: *args and **kwargs
#
# Task: Implement the two functions below.
#
#   summarise(*args)
#       Accepts any number of numeric positional arguments.
#       Returns a tuple of (total, count).
#       e.g. summarise(1, 2, 3) → (6, 3)
#
#   format_record(name, **kwargs)
#       Accepts a name followed by any keyword arguments.
#       Returns a string in the format:
#           "Name: alice | age=30 | city=London"
#       (include all kwargs in the order they were passed)
#       e.g. format_record("alice", age=30, city="London")
#            → "Name: alice | age=30 | city=London"


def summarise(*args):
    # Return (sum_of_args, count_of_args)
    return (sum(args), len(args))


def format_record(name, **kwargs):
    # Return a formatted string "Name: <name> | key=value | ..."
    result = f"Name: {name}"
    for key, value in kwargs.items():
        result += f" | {key}={value}"
    return result


import unittest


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
