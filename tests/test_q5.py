import unittest
import sys
from pathlib import Path

# Add src directory to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from q5 import total_revenue_by_product


class TestTotalRevenue(unittest.TestCase):
    def test_basic(self):
        sales = [
            {"product": "widget", "revenue": 100},
            {"product": "gadget", "revenue": 200},
            {"product": "widget", "revenue": 50},
        ]
        result = total_revenue_by_product(sales)
        self.assertEqual(result, {"widget": 150, "gadget": 200})

    def test_single_product(self):
        sales = [{"product": "widget", "revenue": 75}]
        self.assertEqual(total_revenue_by_product(sales), {"widget": 75})

    def test_empty(self):
        self.assertEqual(total_revenue_by_product([]), {})

    def test_multiple_products(self):
        sales = [
            {"product": "a", "revenue": 10},
            {"product": "b", "revenue": 20},
            {"product": "a", "revenue": 30},
            {"product": "b", "revenue": 40},
        ]
        self.assertEqual(total_revenue_by_product(sales), {"a": 40, "b": 60})


if __name__ == "__main__":
    unittest.main()
