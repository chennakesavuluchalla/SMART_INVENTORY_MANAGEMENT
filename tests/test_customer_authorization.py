
import unittest
from unittest.mock import MagicMock

from services.customer_service import CustomerService


class TestCustomerAuthorization(unittest.TestCase):

    def setUp(self):
        self.service = CustomerService()

        self.service.customer_repository = MagicMock()
        self.service.user_repository = MagicMock()

        self.admin = MagicMock()
        self.admin.user_id = 1

        self.manager = MagicMock()
        self.manager.user_id = 4

        self.employee = MagicMock()
        self.employee.user_id = 3

   
    def set_active_user(self, role, is_active=True):
        active_user = MagicMock()
        active_user.is_active = is_active
        active_user.role = role

        active_user.is_admin.return_value = (role == "ADMIN")
        active_user.is_manager.return_value = (role == "MANAGER")

        self.service.user_repository.get_by_id.return_value = active_user

    # ADMIN AND MANAGER ACCESS

    def test_admin_authorized(self):
        self.set_active_user("ADMIN")

        self.service.authorize_customer_access(self.admin)

    def test_manager_authorized(self):
        self.set_active_user("MANAGER")

        self.service.authorize_customer_access(self.manager)

    # EMPLOYEE ACCESS DENIED

    def test_employee_denied(self):
        self.set_active_user("EMPLOYEE")

        with self.assertRaises(PermissionError):
            self.service.authorize_customer_access(self.employee)

    def test_employee_cannot_add_customer(self):
        self.set_active_user("EMPLOYEE")

        with self.assertRaises(PermissionError):
            self.service.add_customer("Test Customer", self.employee)

    def test_employee_cannot_update_customer(self):
        self.set_active_user("EMPLOYEE")

        with self.assertRaises(PermissionError):
            self.service.update_customer(
                1, "Updated Customer", self.employee
            )

    def test_employee_cannot_view_customer(self):
        self.set_active_user("EMPLOYEE")

        with self.assertRaises(PermissionError):
            self.service.get_customer_by_id(1, self.employee)

    def test_employee_cannot_view_all_customers(self):
        self.set_active_user("EMPLOYEE")

        with self.assertRaises(PermissionError):
            self.service.get_all_customers(self.employee)

    def test_employee_cannot_view_active_customers(self):
        self.set_active_user("EMPLOYEE")

        with self.assertRaises(PermissionError):
            self.service.get_active_customers(self.employee)

    def test_employee_cannot_deactivate_customer(self):
        self.set_active_user("EMPLOYEE")

        with self.assertRaises(PermissionError):
            self.service.deactivate_customer(1, self.employee)

    # ACCOUNT SECURITY

    def test_inactive_user_denied(self):
        self.set_active_user("ADMIN", is_active=False)

        with self.assertRaises(PermissionError):
            self.service.authorize_customer_access(self.admin)

    def test_missing_user_denied(self):

        with self.assertRaises(PermissionError):
            self.service.authorize_customer_access(None)


if __name__ == "__main__":
    unittest.main(verbosity=2)
