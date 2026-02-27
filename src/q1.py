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
