import unittest
import sys
from pathlib import Path

# Add src directory to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from q4 import load_records, filter_records, to_csv_rows, run_pipeline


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
