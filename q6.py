# Q6: OOP – Shopping Cart
#
# Part A: Implement the Item and ShoppingCart classes below.
#
#   Item(name, price, quantity=1)
#     - Stores name (str), price (float), quantity (int)
#     - .subtotal()  → price * quantity
#     - __repr__     → "Item('apple', 0.5, 3)"
#
#   ShoppingCart()
#     - .add(item: Item)  → adds an Item to the cart
#     - .total()                       → sum of all item subtotals
#     - .total_quantity  (property)        → total number of individual items (sum of quantities)
#     - .clear()                       → removes all items from the cart
#
# Part B: Implement DiscountCart, a subclass of ShoppingCart.
#
#   DiscountCart(discount)
#     - discount is a float between 0 and 1 (e.g. 0.1 means 10% off)
#     - .total() → applies the discount to the parent total
#
# Discussion questions (no code needed – be ready to talk through these):
#   - When would you use a subclass versus composing a discount object inside ShoppingCart?
#   - What would you change if items could be updated in-place (e.g. adding more of the same item)?
#   - How would you make Item immutable?


class Item:
    def __init__(self, name: str, price: float, quantity: int = 1):
        # Implement
        self.name = name
        self.price = price
        self.quantity = quantity

    def subtotal(self) -> float:
        # Implement
        return self.price * self.quantity

    def __repr__(self) -> str:
        # Implement – produce e.g. "Item('apple', 0.5, 3)"
        return f"Item('{self.name}', {self.price}, {self.quantity})"


class ShoppingCart:
    def __init__(self):
        # Implement
        self.items = []

    def add(self, item: "Item") -> None:
        # Implement
        self.items.append(item)

    def total(self) -> float:
        # Implement
        return sum(item.subtotal() for item in self.items)

    @property
    def total_quantity(self) -> int:
        # Implement
        return sum(item.quantity for item in self.items)

    def clear(self) -> None:
        # Implement
        self.items = []


class DiscountCart(ShoppingCart):
    def __init__(self, discount: float):
        # Implement – call super().__init__() and store the discount
        super().__init__()
        self.discount = discount

    def total(self) -> float:
        # Implement – apply discount to parent total
        parent_total = super().total()
        return parent_total * (1 - self.discount)


import unittest


class TestItem(unittest.TestCase):
    def test_subtotal_single(self):
        self.assertAlmostEqual(Item("apple", 0.5).subtotal(), 0.5)

    def test_subtotal_quantity(self):
        self.assertAlmostEqual(Item("apple", 0.5, 3).subtotal(), 1.5)

    def test_repr(self):
        self.assertEqual(repr(Item("apple", 0.5, 3)), "Item('apple', 0.5, 3)")


class TestShoppingCart(unittest.TestCase):
    def setUp(self):
        self.cart = ShoppingCart()

    def test_empty_total(self):
        self.assertAlmostEqual(self.cart.total(), 0.0)

    def test_empty_total_quantity(self):
        self.assertEqual(self.cart.total_quantity, 0)

    def test_add_and_total(self):
        self.cart.add(Item("apple", 0.5, 3))
        self.cart.add(Item("bread", 1.2))
        self.assertAlmostEqual(self.cart.total(), 2.7)

    def test_total_quantity(self):
        self.cart.add(Item("apple", 0.5, 3))
        self.cart.add(Item("bread", 1.2, 2))
        self.assertEqual(self.cart.total_quantity, 5)

    def test_clear(self):
        self.cart.add(Item("apple", 0.5, 3))
        self.cart.clear()
        self.assertAlmostEqual(self.cart.total(), 0.0)
        self.assertEqual(self.cart.total_quantity, 0)


class TestDiscountCart(unittest.TestCase):
    def test_ten_percent_discount(self):
        cart = DiscountCart(discount=0.1)
        cart.add(Item("apple", 10.0))
        self.assertAlmostEqual(cart.total(), 9.0)

    def test_zero_discount(self):
        cart = DiscountCart(discount=0.0)
        cart.add(Item("apple", 5.0, 2))
        self.assertAlmostEqual(cart.total(), 10.0)

    def test_discount_cart_is_shopping_cart(self):
        self.assertTrue(issubclass(DiscountCart, ShoppingCart))

    def test_total_quantity_inherited(self):
        cart = DiscountCart(discount=0.2)
        cart.add(Item("apple", 1.0, 4))
        self.assertEqual(cart.total_quantity, 4)


if __name__ == "__main__":
    unittest.main()
