
class SalesReturn:

    def __init__(
        self,
        return_id,
        sale_id,
        user_id,
        return_date,
        total_refund,
        refund_method,
        status,
        reason=None,
        notes=None
    ):
        self.return_id = return_id
        self.sale_id = sale_id
        self.user_id = user_id
        self.return_date = return_date
        self.total_refund = total_refund
        self.refund_method = refund_method
        self.status = status
        self.reason = reason
        self.notes = notes

    def is_return_completed(self):
        return self.status == "COMPLETED"

    def is_return_cancelled(self):
        return self.status == "CANCELLED"

    def get_return_details(self):
        return {
            "return_id": self.return_id,
            "sale_id": self.sale_id,
            "user_id": self.user_id,
            "return_date": self.return_date,
            "total_refund": self.total_refund,
            "refund_method": self.refund_method,
            "status": self.status,
            "reason": self.reason,
            "notes": self.notes
        }
