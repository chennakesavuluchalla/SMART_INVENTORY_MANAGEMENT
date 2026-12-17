
class Sale:

    def __init__(
        self,
        sale_id,
        customer_id,
        user_id,
        sale_date,
        total_amount,
        payment_method,
        status,
        notes=None
    ):

        self.sale_id = sale_id
        self.customer_id = customer_id
        self.user_id = user_id
        self.sale_date = sale_date
        self.total_amount = total_amount
        self.payment_method = payment_method
        self.status = status
        self.notes = notes

    def is_sale_completed(self):
        return self.status == "COMPLETED"

    def is_sale_cancelled(self):
        return self.status == "CANCELLED"

    def is_sale_refunded(self):
        return self.status == "REFUNDED"

    def get_sale_details(self):

        return (
            f"Sale ID: {self.sale_id}\n"
            f"Customer ID: {self.customer_id}\n"
            f"User ID: {self.user_id}\n"
            f"Sale Date: {self.sale_date}\n"
            f"Total Amount: {self.total_amount}\n"
            f"Payment Method: {self.payment_method}\n"
            f"Status: {self.status}\n"
            f"Notes: {self.notes}"
        )
