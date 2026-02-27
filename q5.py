# Q5: Debugging – Find and Fix the Bugs
#
# The function below is supposed to:
#   - Accept a list of sales records (each a dict with "product" and "revenue")
#   - Sum the revenue for each product
#   - Return a dict mapping product name → total revenue
#
# It currently contains exactly 3 bugs. Find them all and fix them.


def total_revenue_by_product(sales):
    """
    sales: list of dicts with keys "product" and "revenue"
    returns: dict mapping product name -> total revenue
    """
    totals = {}
    for sale in sales:
        product = sale["product"]
        revenue = sale["revenue"]
        if product in totals:
            totals[product] += revenue
        else:
            totals[product] = revenue
    return totals


import unittest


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
