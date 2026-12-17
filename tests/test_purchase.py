
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from models.purchase import Purchase

purchase = Purchase(
    purchase_id=1,
    supplier_id=1,
    user_id=1,
    purchase_date="2026-12-08",
    total_amount=50000.00,
    status="COMPLETED",
    notes="Purchase of laptop inventory"
)

print("\n--- Purchase Details ---")
print(purchase.get_purchase_details())

print("\nPurchase Completed:", purchase.is_purchase_completed())

