from repositories.user_repository import UserRepository
from services.sale_service import SaleService

user_repository = UserRepository()
sale_service = SaleService()

admin = user_repository.get_by_id(1)

if admin is None:
    print("Admin account not found.")

else:

    print("\n========== ADMIN SALES ACCESS TESTS ==========")

    tests = [
        ("View All Sales", lambda: sale_service.get_all_sales(admin)),
        ("Search Sale", lambda: sale_service.get_sale_by_id(1, admin)),
        ("View Sales by Customer", lambda: sale_service.get_sales_by_customer(1, admin)),
        ("View Sales by Status", lambda: sale_service.get_sales_by_status("REFUNDED", admin))
    ]

    passed = 0

    for test_name, test_function in tests:

        try:
            test_function()
            print("TEST PASSED:", test_name, "access allowed.")
            passed += 1

        except Exception as error:
            print("TEST FAILED:", test_name, "-", error)

    print("\nSuccessful tests:", passed, "out of 4")
