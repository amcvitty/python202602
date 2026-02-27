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
