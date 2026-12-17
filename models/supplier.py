class Supplier:

    def __init__(
        self,
        supplier_id,
        supplier_name,
        contact_person,
        phone,
        email,
        address,
        is_active
    ):

        self.supplier_id = supplier_id
        self.supplier_name = supplier_name
        self.contact_person = contact_person
        self.phone = phone
        self.email = email
        self.address = address
        self.is_active = is_active



    def is_supplier_active(self):
        return bool(self.is_active)



    def get_supplier_details(self):

        return (
            f"Supplier ID: {self.supplier_id}\n"
            f"Supplier Name: {self.supplier_name}\n"
            f"Contact Person: {self.contact_person}\n"
            f"Phone: {self.phone}\n"
            f"Email: {self.email}\n"
            f"Address: {self.address}\n"
            f"Active: {self.is_supplier_active()}"
        )
