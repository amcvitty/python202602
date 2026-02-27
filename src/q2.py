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
# Write your predicted output here as a comment:
#   line 1: local
#   line 2: enclosed
#   line 3: global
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
    # Implement using a closure
    count = 0

    def counter():
        nonlocal count
        count += 1
        return count

    return counter


_global_value = 0


def increment_global():
    """
    Increment the module-level variable `_global_value` by 1.
    Use the `global` keyword.
    """
    # Use the global keyword to modify _global_value
    global _global_value
    _global_value += 1
