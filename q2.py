# Q2: Variable Scope – the LEGB Rule
#
# Python resolves variable names in this order:
#   L – Local:     names assigned inside the current function
#   E – Enclosing: names in any enclosing function scopes (closures)
#   G – Global:    names assigned at module level
#   B – Built-in:  Python's built-in names (len, print, range, …)
#
# ── Part A – Predict the output ──────────────────────────────────────────────
#
# Read the snippet below and write down what you expect it to print,
# then run it to check.
#
#   x = "global"
#
#   def outer():
#       x = "enclosed"
#       def inner():
#           x = "local"
#           print(x)
#       inner()
#       print(x)
#
#   outer()
#   print(x)
#
# TODO: write your predicted output here as a comment:
#   line 1: ?
#   line 2: ?
#   line 3: ?
#
# ── Part B – Implement the functions below ────────────────────────────────────


def make_counter():
    """
    Return a function that, each time it is called, returns the next integer
    starting from 1.  The counter state must live in the *enclosing* scope
    (not a global variable).

    Example:
        counter = make_counter()
        counter()  # → 1
        counter()  # → 2
        counter()  # → 3
    """
    # TODO: implement using a closure
    pass


_global_value = 0


def increment_global():
    """
    Increment the module-level variable `_global_value` by 1.
    Use the `global` keyword.
    """
    # TODO: use the global keyword to modify _global_value
    pass


import unittest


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
        global _global_value
        _global_value = 0
        increment_global()
        self.assertEqual(_global_value, 1)
        increment_global()
        self.assertEqual(_global_value, 2)


if __name__ == "__main__":
    unittest.main()
