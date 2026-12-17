import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from repositories.supplier_repository import SupplierRepository

supplier_repository = SupplierRepository()

print("Supplier Repository initialized successfully!")


supplier = supplier_repository.get_by_id(1)

if supplier:
    print("\nSupplier found!")
    print(supplier.get_supplier_details())
else:
    print("Supplier not found.")


import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from repositories.supplier_repository import SupplierRepository

supplier_repository = SupplierRepository()

print("Supplier Repository initialized successfully!")



suppliers = supplier_repository.get_all()

print("\n--- All Suppliers ---")

if not suppliers:
    print("No suppliers found.")

for supplier in suppliers:
    print("\n" + supplier.get_supplier_details())
    print("-" * 40)




from models.supplier import Supplier

new_supplier = Supplier(
    supplier_id=None,
    supplier_name="Tech World Solutions",
    contact_person="Arun Kumar",
    phone="9876501234",
    email="techworld@example.com",
    address="Secunderabad, Telangana",
    is_active=1
)

new_supplier_id = supplier_repository.add_supplier(new_supplier)

print("\nSupplier added successfully!")
print("New Supplier ID:", new_supplier_id)





supplier = supplier_repository.get_by_id(2)

if supplier:
    supplier.supplier_name = "Tech World Electronics"
    supplier.contact_person = "Arun Kumar"
    supplier.phone = "9876501234"
    supplier.email = "electronics@example.com"
    supplier.address = "Hyderabad, Telangana"

    result = supplier_repository.update_supplier(supplier)

    if result > 0:
        print("\nSupplier updated successfully!")
    else:
        print("\nNo supplier details were changed.")
else:
    print("Supplier not found.")
