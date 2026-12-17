import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from models.supplier import Supplier

supplier = Supplier(
    supplier_id=1,
    supplier_name="ABC Technologies",
    contact_person="Rahul Sharma",
    phone="9876543210",
    email="abc@example.com",
    address="Hyderabad, Telangana",
    is_active=1
)

print("Supplier object created successfully!")
print("Supplier Active:", supplier.is_supplier_active())
print("\n" + supplier.get_supplier_details())

