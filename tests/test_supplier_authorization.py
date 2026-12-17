
import unittest
from unittest.mock import MagicMock

from services.supplier_service import SupplierService
from models.user import User


class TestSupplierAuthorization(unittest.TestCase):

    def setUp(self):
        self.service = SupplierService()

        self.service.user_repository = MagicMock()
        self.service.supplier_repository = MagicMock()

    def set_active_user(self, role, is_active=True):
        user = User(
            user_id=1,
            username="test_user",
            full_name="Test User",
            email="test@example.com",
            role=role,
            is_active=is_active
        )

        self.service.user_repository.get_by_id.return_value = user

        return user

    def test_admin_authorized(self):
        user = self.set_active_user("ADMIN")

        self.assertTrue(
            self.service.authorize_supplier_access(user)
        )

    def test_manager_authorized(self):
        user = self.set_active_user("MANAGER")

        self.assertTrue(
            self.service.authorize_supplier_access(user)
        )

    def test_employee_denied(self):
        user = self.set_active_user("EMPLOYEE")

        with self.assertRaises(PermissionError):
            self.service.authorize_supplier_access(user)

    def test_inactive_user_denied(self):
        user = self.set_active_user("ADMIN", False)

        with self.assertRaises(PermissionError):
            self.service.authorize_supplier_access(user)

    def test_missing_user_denied(self):
        with self.assertRaises(PermissionError):
            self.service.authorize_supplier_access(None)

    def test_employee_cannot_add_supplier(self):
        user = self.set_active_user("EMPLOYEE")

        with self.assertRaises(PermissionError):
            self.service.add_supplier(MagicMock(), user)

        self.service.supplier_repository.add_supplier.assert_not_called()

    def test_employee_cannot_update_supplier(self):
        user = self.set_active_user("EMPLOYEE")

        with self.assertRaises(PermissionError):
            self.service.update_supplier(MagicMock(), user)

        self.service.supplier_repository.update_supplier.assert_not_called()

    def test_employee_cannot_delete_supplier(self):
        user = self.set_active_user("EMPLOYEE")

        with self.assertRaises(PermissionError):
            self.service.delete_supplier(1, user)

        self.service.supplier_repository.delete_supplier.assert_not_called()

    def test_employee_cannot_view_all_suppliers(self):
        user = self.set_active_user("EMPLOYEE")

        with self.assertRaises(PermissionError):
            self.service.get_all_suppliers(user)

        self.service.supplier_repository.get_all.assert_not_called()

    def test_employee_cannot_search_supplier(self):
        user = self.set_active_user("EMPLOYEE")

        with self.assertRaises(PermissionError):
            self.service.get_supplier(1, user)

        self.service.supplier_repository.get_by_id.assert_not_called()

    def test_employee_cannot_view_active_suppliers(self):
        user = self.set_active_user("EMPLOYEE")

        with self.assertRaises(PermissionError):
            self.service.get_active_suppliers(user)

        self.service.supplier_repository.get_all.assert_not_called()


if __name__ == "__main__":
    unittest.main()
