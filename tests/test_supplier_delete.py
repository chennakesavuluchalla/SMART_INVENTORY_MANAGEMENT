import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from repositories.supplier_repository import SupplierRepository

supplier_repository = SupplierRepository()

result = supplier_repository.delete_supplier(3)

if result > 0:
    print("Supplier deactivated successfully!")
else:
    print("Supplier not found or already deactivated.")
