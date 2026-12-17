
import unittest
from unittest.mock import MagicMock, patch

from operations.supplier_operations import SupplierOperations
from models.user import User


class TestSupplierOperations(unittest.TestCase):

    def setUp(self):
        self.operations = SupplierOperations()
        self.operations.supplier_service = MagicMock()

        self.admin = User(
            1, "admin", "Administrator",
            "admin@example.com", "ADMIN", True
        )

        self.manager = User(
            4, "manager", "Manager",
            "manager@example.com", "MANAGER", True
        )

        self.employee = User(
            3, "employee", "Employee",
            "employee@example.com", "EMPLOYEE", True
        )

    def test_admin_can_view_all_suppliers(self):
        self.operations.supplier_service.get_all_suppliers.return_value = []

        self.operations.view_all_suppliers(self.admin)

        self.operations.supplier_service.get_all_suppliers.assert_called_once_with(
            self.admin
        )

    def test_manager_can_view_active_suppliers(self):
        self.operations.supplier_service.get_active_suppliers.return_value = []

        self.operations.view_active_suppliers(self.manager)

        self.operations.supplier_service.get_active_suppliers.assert_called_once_with(
            self.manager
        )

    def test_employee_search_is_rejected_by_service(self):
        self.operations.supplier_service.get_supplier.side_effect = PermissionError(
            "You do not have permission."
        )

        with patch("builtins.input", return_value="1"):
            self.operations.search_supplier(self.employee)

        self.operations.supplier_service.get_supplier.assert_called_once_with(
            1, self.employee
        )


if __name__ == "__main__":
    unittest.main()
