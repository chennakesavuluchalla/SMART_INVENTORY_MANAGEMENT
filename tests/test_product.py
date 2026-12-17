
import unittest

from models.product import Product


class TestProduct(unittest.TestCase):

    def setUp(self):
        self.product = Product(
            product_id=1,
            product_name="Laptop",
            sku="LAP001",
            category_id=1,
            supplier_id=1,
            description="Business Laptop",
            purchase_price=45000.00,
            selling_price=55000.00,
            quantity_in_stock=3,
            reorder_level=5,
            is_active=True
        )

    def test_product_is_active(self):
        self.assertTrue(self.product.is_product_active())

    def test_product_is_low_stock(self):
        self.assertTrue(self.product.is_low_stock())

    def test_profit_per_unit(self):
        self.assertEqual(
            self.product.get_profit_per_unit(),
            10000.00
        )

    def test_product_details(self):
        details = self.product.get_product_details()

        self.assertIsNotNone(details)
        self.assertIn("Laptop", details)
        self.assertIn("LAP001", details)


if __name__ == "__main__":
    unittest.main()
