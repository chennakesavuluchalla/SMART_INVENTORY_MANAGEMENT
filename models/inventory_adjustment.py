
class InventoryAdjustment:

    def __init__(
        self,
        adjustment_id,
        product_id,
        user_id,
        adjustment_type,
        quantity,
        reason,
        notes=None,
        adjustment_date=None
    ):
        self.adjustment_id = adjustment_id
        self.product_id = product_id
        self.user_id = user_id
        self.adjustment_type = adjustment_type
        self.quantity = quantity
        self.reason = reason
        self.notes = notes
        self.adjustment_date = adjustment_date

    def is_increase(self):
        return self.adjustment_type == "INCREASE"

    def is_decrease(self):
        return self.adjustment_type == "DECREASE"

    def get_adjustment_details(self):
        return {
            "adjustment_id": self.adjustment_id,
            "product_id": self.product_id,
            "user_id": self.user_id,
            "adjustment_type": self.adjustment_type,
            "quantity": self.quantity,
            "reason": self.reason,
            "notes": self.notes,
            "adjustment_date": self.adjustment_date
        }
