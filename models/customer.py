
class Customer:

    def __init__(
        self,
        customer_id,
        customer_name,
        phone=None,
        email=None,
        address=None,
        is_active=True,
        created_at=None
    ):

        self.customer_id = customer_id
        self.customer_name = customer_name
        self.phone = phone
        self.email = email
        self.address = address
        self.is_active = is_active
        self.created_at = created_at

    def is_customer_active(self):
        return bool(self.is_active)

    def get_customer_details(self):

        return (
            f"Customer ID: {self.customer_id}\n"
            f"Customer Name: {self.customer_name}\n"
            f"Phone: {self.phone}\n"
            f"Email: {self.email}\n"
            f"Address: {self.address}\n"
            f"Active: {self.is_active}\n"
            f"Created At: {self.created_at}"
        )
