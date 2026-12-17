
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from services.supplier_service import SupplierService
from repositories.user_repository import UserRepository


supplier_service = SupplierService()
user_repository = UserRepository()

# Get the ADMIN user from the database
user = user_repository.get_by_id(1)

if user is None:
    print("Admin user not found. Tests cannot continue.")
else:
    # Test 1: Get supplier by ID
    supplier = supplier_service.get_supplier(1, user)

    print("\n--- Supplier Details ---")
    if supplier:
        print(supplier.get_supplier_details())
    else:
        print("Supplier not found.")

    # Test 2: Get all suppliers
    suppliers = supplier_service.get_all_suppliers(user)

    print("\n--- All Suppliers ---")
    for item in suppliers:
        print(item.supplier_id, item.supplier_name)

    # Test 3: Get active suppliers
    active_suppliers = supplier_service.get_active_suppliers(user)

    print("\n--- Active Suppliers ---")
    for item in active_suppliers:
        print(item.supplier_id, item.supplier_name)
