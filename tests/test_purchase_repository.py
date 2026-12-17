
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from repositories.purchase_repository import PurchaseRepository

purchase_repository = PurchaseRepository()

# Test 1: Get all purchases
purchases = purchase_repository.get_all()

print("\n--- All Purchases ---")

for purchase in purchases:
    print(purchase.get_purchase_details())
    print("-" * 40)

# Test 2: Search purchase by ID
purchase = purchase_repository.get_by_id(1)

print("\n--- Search Purchase ---")

if purchase:
    print(purchase.get_purchase_details())
else:
    print("Purchase not found.")

# Test 3: Get purchases by supplier
supplier_purchases = purchase_repository.get_by_supplier(1)

print("\n--- Purchases by Supplier ID 1 ---")

for purchase in supplier_purchases:
    print(purchase.get_purchase_details())

# Test 4: Get completed purchases
completed_purchases = purchase_repository.get_by_status("COMPLETED")

print("\n--- Completed Purchases ---")

for purchase in completed_purchases:
    print(purchase.get_purchase_details())
