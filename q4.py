# Q4: Application Structure – Mini Data Pipeline
#
# Task: Implement a simple data pipeline that:
#   1. Ingests a list of records (provided as Python dicts)
#   2. Filters records based on a minimum age
#   3. Transforms each record to a CSV-style string "name,age"
#   4. Returns the transformed results as a list
#
# Implement the three stage functions and run_pipeline which wires them together.
#
# Discussion questions (no code needed – be ready to talk through these):
#   - How would you split this into separate modules in a larger project?
#   - Where would you add error handling and logging?
#   - How would you read from a real JSON file and write to a real CSV file?


def load_records(data: list) -> list:
    """Ingestion step – return the records as-is."""
    # Implement
    return data


def filter_records(records: list, min_age: int) -> list:
    """Return only records where age >= min_age."""
    # Implement
    return [record for record in records if record["age"] >= min_age]


def to_csv_rows(records: list) -> list:
    """
    Transform each record dict into a CSV string "name,age".
    Example: {"name": "alice", "age": 30} → "alice,30"
    """
    # Implement
    return [f"{record['name']},{record['age']}" for record in records]


def run_pipeline(data: list, min_age: int) -> list:
    """Load, filter, then convert records to CSV rows."""
    # Call the three functions above in sequence
    records = load_records(data)
    filtered = filter_records(records, min_age)
    csv_rows = to_csv_rows(filtered)
    return csv_rows


import unittest


class TestPipeline(unittest.TestCase):
    DATA = [
        {"name": "alice", "age": 30},
        {"name": "bob", "age": 17},
        {"name": "carol", "age": 25},
        {"name": "dave", "age": 15},
    ]

    def test_load_records(self):
        self.assertEqual(load_records(self.DATA), self.DATA)

    def test_filter_keeps_valid(self):
        result = filter_records(self.DATA, min_age=18)
        names = [r["name"] for r in result]
        self.assertIn("alice", names)
        self.assertIn("carol", names)

    def test_filter_removes_underage(self):
        result = filter_records(self.DATA, min_age=18)
        names = [r["name"] for r in result]
        self.assertNotIn("bob", names)
        self.assertNotIn("dave", names)

    def test_to_csv_rows(self):
        records = [{"name": "alice", "age": 30}, {"name": "bob", "age": 25}]
        self.assertEqual(to_csv_rows(records), ["alice,30", "bob,25"])

    def test_run_pipeline_includes(self):
        result = run_pipeline(self.DATA, min_age=18)
        self.assertIn("alice,30", result)
        self.assertIn("carol,25", result)

    def test_run_pipeline_excludes(self):
        result = run_pipeline(self.DATA, min_age=18)
        self.assertNotIn("bob,17", result)
        self.assertNotIn("dave,15", result)


if __name__ == "__main__":
    unittest.main()
