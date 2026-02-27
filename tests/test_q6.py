import unittest
import sys
from pathlib import Path

# Add src directory to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from q6 import Item, ShoppingCart, DiscountCart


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
