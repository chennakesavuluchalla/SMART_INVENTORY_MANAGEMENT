
import unittest
from unittest.mock import MagicMock, patch

from operations.category_operations import CategoryOperations


class TestCategoryOperations(unittest.TestCase):

    def setUp(self):
        self.operations = CategoryOperations()

        self.admin = MagicMock()
        self.admin.user_id = 1

        self.manager = MagicMock()
        self.manager.user_id = 4

        self.employee = MagicMock()
        self.employee.user_id = 3

    @patch("operations.category_operations.CategoryService")
    def test_admin_can_view_categories(self, mock_service):
        mock_instance = mock_service.return_value
        mock_instance.get_all_categories.return_value = []

        self.operations.category_service = mock_instance

        self.operations.view_all_categories(self.admin)

        mock_instance.get_all_categories.assert_called_once_with(
            self.admin
        )

    @patch("operations.category_operations.CategoryService")
    def test_manager_can_view_categories(self, mock_service):
        mock_instance = mock_service.return_value
        mock_instance.get_all_categories.return_value = []

        self.operations.category_service = mock_instance

        self.operations.view_all_categories(self.manager)

        mock_instance.get_all_categories.assert_called_once_with(
            self.manager
        )

    @patch("operations.category_operations.CategoryService")
    def test_employee_permission_denied(self, mock_service):
        mock_instance = mock_service.return_value
        mock_instance.get_all_categories.side_effect = PermissionError(
            "Access denied"
        )

        self.operations.category_service = mock_instance

        self.operations.view_all_categories(self.employee)

        mock_instance.get_all_categories.assert_called_once_with(
            self.employee
        )


if __name__ == "__main__":
    unittest.main()
