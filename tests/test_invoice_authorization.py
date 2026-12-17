import os
import sys

# Add the project root to Python's module search path.
project_root = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)
sys.path.insert(0, project_root)

from repositories.user_repository import UserRepository
from services.invoice_service import InvoiceService

user_repository = UserRepository()
invoice_service = InvoiceService()

manager = user_repository.get_by_id(4)

if manager is None:
    print("TEST FAILED: Manager account not found.")

else:
    try:
        invoice_service.get_invoice(1, manager)
        print("TEST PASSED: Manager is authorized to access invoices.")

    except PermissionError as error:
        print("TEST FAILED: Manager access denied.", error)

    except ValueError as error:
        # Sale ID 1 is refunded, so invoice validation should reject it.
        if "completed sales" in str(error).lower():
            print(
                "TEST PASSED: Manager authorization succeeded. "
                "Invoice rejected because Sale ID 1 is refunded."
            )
        else:
            print("UNEXPECTED VALIDATION ERROR:", error)

    except Exception as error:
        print("UNEXPECTED RESULT:", error)
