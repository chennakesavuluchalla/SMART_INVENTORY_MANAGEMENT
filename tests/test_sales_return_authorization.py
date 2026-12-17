
import os
import sys

project_root = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)
sys.path.insert(0, project_root)

from repositories.user_repository import UserRepository
from services.sales_return_service import SalesReturnService


user_repository = UserRepository()
return_service = SalesReturnService()

admin = user_repository.get_by_id(1)

if admin is None:
    print("TEST FAILED: Admin account not found.")

else:

    print("\n========== ADMIN SALES RETURN ACCESS TESTS ==========")

    tests = [
        (
            "View All Returns",
            lambda: return_service.get_all_returns(admin)
        ),
        (
            "Search Return by ID",
            lambda: return_service.get_return_by_id(3, admin)
        )
    ]

    passed = 0

    for test_name, test_function in tests:

        try:
            test_function()
            print("TEST PASSED:", test_name, "access allowed.")
            passed += 1

        except Exception as error:
            print("TEST FAILED:", test_name, "-", error)

    print("\nSuccessful tests:", passed, "out of 2")
