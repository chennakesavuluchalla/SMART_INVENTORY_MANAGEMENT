
class Purchase:

    def __init__(
        self,
        purchase_id,
        supplier_id,
        user_id,
        purchase_date,
        total_amount,
        status,
        notes=None
    ):

        self.purchase_id = purchase_id
        self.supplier_id = supplier_id
        self.user_id = user_id
        self.purchase_date = purchase_date
        self.total_amount = total_amount
        self.status = status
        self.notes = notes
                

    def is_purchase_completed(self):
        return self.status == "COMPLETED"

    def get_purchase_details(self):

        return (
            f"Purchase ID: {self.purchase_id}\n"
            f"Supplier ID: {self.supplier_id}\n"
            f"User ID: {self.user_id}\n"
            f"Purchase Date: {self.purchase_date}\n"
            f"Total Amount: {self.total_amount}\n"
            f"Status: {self.status}\n"
            f"Notes: {self.notes}\n"
        )
