
import unittest
from unittest.mock import MagicMock, patch

from services.product_service import ProductService


class TestProductAuthorization(unittest.TestCase):

    def setUp(self):
        self.product_repository = MagicMock()
        self.user_repository = MagicMock()

        self.service = ProductService()

        self.service.product_repository = self.product_repository
        self.service.user_repository = self.user_repository

        self.admin = MagicMock()
        self.admin.user_id = 1

        self.manager = MagicMock()
        self.manager.user_id = 4

        self.employee = MagicMock()
        self.employee.user_id = 3

        self.inactive_user = MagicMock()
        self.inactive_user.user_id = 5

    def set_active_user(self, role, is_active=True):
        active_user = MagicMock()
        active_user.is_active = is_active
        active_user.role = role

        self.user_repository.get_by_id.return_value = active_user

    # ==========================================
    # AUTHORIZATION HELPER TESTS
    # ==========================================

    def test_admin_authorized(self):
        self.set_active_user("ADMIN")

        self.assertTrue(
            self.service.authorize_product_access(
                self.admin, ("ADMIN", "MANAGER")
            )
        )

    def test_manager_authorized(self):
        self.set_active_user("MANAGER")

        self.assertTrue(
            self.service.authorize_product_access(
                self.manager, ("ADMIN", "MANAGER")
            )
        )

    def test_employee_denied_product_management(self):
        self.set_active_user("EMPLOYEE")

        with self.assertRaises(PermissionError):
            self.service.authorize_product_access(
                self.employee, ("ADMIN", "MANAGER")
            )

    def test_employee_allowed_product_search(self):
        self.set_active_user("EMPLOYEE")

        self.assertTrue(
            self.service.authorize_product_access(
                self.employee,
                ("ADMIN", "MANAGER", "EMPLOYEE")
            )
        )

    def test_inactive_user_denied(self):
        self.set_active_user("ADMIN", is_active=False)

        with self.assertRaises(PermissionError):
            self.service.authorize_product_access(
                self.inactive_user, ("ADMIN", "MANAGER")
            )

    def test_missing_user_denied(self):
        with self.assertRaises(PermissionError):
            self.service.authorize_product_access(
                None, ("ADMIN", "MANAGER")
            )

    # ==========================================
    # PRODUCT MANAGEMENT TESTS
    # ==========================================

    def test_employee_cannot_add_product(self):
        self.set_active_user("EMPLOYEE")

        with self.assertRaises(PermissionError):
            self.service.add_product(MagicMock(), self.employee)

        self.product_repository.get_by_sku.assert_not_called()
        self.product_repository.add_product.assert_not_called()

    def test_employee_cannot_update_product(self):
        self.set_active_user("EMPLOYEE")

        product = MagicMock()
        product.product_id = 1

        with self.assertRaises(PermissionError):
            self.service.update_product(product, self.employee)

        self.product_repository.get_by_id.assert_not_called()
        self.product_repository.update_product.assert_not_called()

    def test_employee_cannot_delete_product(self):
        self.set_active_user("EMPLOYEE")

        with self.assertRaises(PermissionError):
            self.service.delete_product(1, self.employee)

        self.product_repository.get_by_id.assert_not_called()
        self.product_repository.delete_product.assert_not_called()

    def test_employee_cannot_view_all_products(self):
        self.set_active_user("EMPLOYEE")

        with self.assertRaises(PermissionError):
            self.service.get_all_products(self.employee)

        self.product_repository.get_all.assert_not_called()

    def test_employee_cannot_view_low_stock_products(self):
        self.set_active_user("EMPLOYEE")

        with self.assertRaises(PermissionError):
            self.service.get_low_stock_products(self.employee)

        self.product_repository.get_low_stock_products.assert_not_called()

    # ==========================================
    # EMPLOYEE READ ACCESS TESTS
    # ==========================================

    def test_employee_can_view_active_products(self):
        self.set_active_user("EMPLOYEE")
        self.product_repository.get_all.return_value = []

        result = self.service.get_active_products(self.employee)

        self.assertEqual(result, [])
        self.product_repository.get_all.assert_called_once()

    def test_employee_can_search_product(self):
        self.set_active_user("EMPLOYEE")

        expected_product = MagicMock()
        self.product_repository.get_by_id.return_value = expected_product

        result = self.service.get_product(1, self.employee)

        self.assertIs(result, expected_product)
        self.product_repository.get_by_id.assert_called_once_with(1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
