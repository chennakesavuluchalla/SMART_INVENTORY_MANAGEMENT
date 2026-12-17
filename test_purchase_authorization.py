from repositories.user_repository import UserRepository
from services.purchase_service import PurchaseService

user_repository = UserRepository()
purchase_service = PurchaseService()

# Fetch the existing MANAGER account
manager = user_repository.get_by_id(4)

if manager is None:
    print("Manager account not found.")

else:
    print("Testing manager purchase authorization...")

    try:
        purchase_service.authorize_purchase_access(manager)

        print("TEST PASSED: Manager is authorized to manage purchases.")

    except PermissionError as e:
        print("TEST FAILED:", e)
