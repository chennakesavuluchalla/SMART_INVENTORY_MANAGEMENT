
from repositories.customer_repository import CustomerRepository
from repositories.user_repository import UserRepository


class CustomerService:

    def __init__(self):
        self.customer_repository = CustomerRepository()
        self.user_repository = UserRepository()

    # ---------------- AUTHORIZATION ----------------

    def authorize_customer_access(self, user):

        if user is None or not hasattr(user, "user_id"):
            raise PermissionError("Authentication required.")

        active_user = self.user_repository.get_by_id(user.user_id)

        if active_user is None or not active_user.is_active:
            raise PermissionError("User account is inactive or invalid.")

        if not (active_user.is_admin() or active_user.is_manager()):
            raise PermissionError(
                "You do not have permission to manage customers."
            )

        return True

    # ---------------- VALIDATION ----------------

    def validate_customer_id(self, customer_id):

        if isinstance(customer_id, bool) or not isinstance(customer_id, int):
            raise ValueError("Customer ID must be an integer.")

        if customer_id <= 0:
            raise ValueError("Customer ID must be greater than zero.")

        customer = self.customer_repository.get_by_id(customer_id)

        if customer is None:
            raise ValueError("Customer does not exist.")

        if not customer.is_customer_active():
            raise ValueError("Customer is inactive.")

        return customer

    def validate_customer_name(self, customer_name):

        if not isinstance(customer_name, str):
            raise ValueError("Customer name must be text.")

        customer_name = customer_name.strip()

        if not customer_name:
            raise ValueError("Customer name cannot be empty.")

        if len(customer_name) > 150:
            raise ValueError("Customer name cannot exceed 150 characters.")

        return customer_name

    def validate_phone(self, phone):

        if phone is None or phone == "":
            return None

        if not isinstance(phone, str):
            raise ValueError("Phone number must be text.")

        phone = phone.strip()

        if not phone:
            return None

        if not phone.isdigit():
            raise ValueError("Phone number must contain only digits.")

        if len(phone) < 10 or len(phone) > 20:
            raise ValueError("Phone number must contain 10 to 20 digits.")

        return phone

    def validate_email(self, email):

        if email is None or email == "":
            return None

        if not isinstance(email, str):
            raise ValueError("Email must be text.")

        email = email.strip().lower()

        if not email:
            return None

        if len(email) > 150:
            raise ValueError("Email cannot exceed 150 characters.")

        parts = email.split("@")

        if len(parts) != 2 or not parts[0] or not parts[1]:
            raise ValueError("Invalid email address.")

        if "." not in parts[1]:
            raise ValueError("Invalid email address.")

        return email

    def validate_address(self, address):

        if address is None or address == "":
            return None

        if not isinstance(address, str):
            raise ValueError("Address must be text.")

        address = address.strip()

        if not address:
            return None

        if len(address) > 65535:
            raise ValueError("Address is too long.")

        return address

    # ---------------- ADD CUSTOMER ----------------

    def add_customer(
        self, customer_name, user,
        phone=None, email=None, address=None
    ):

        self.authorize_customer_access(user)

        customer_name = self.validate_customer_name(customer_name)
        phone = self.validate_phone(phone)
        email = self.validate_email(email)
        address = self.validate_address(address)

        from models.customer import Customer

        customer = Customer(
            customer_id=None,
            customer_name=customer_name,
            phone=phone,
            email=email,
            address=address
        )

        return self.customer_repository.add_customer(customer)

    # ---------------- UPDATE CUSTOMER ----------------

    def update_customer(
        self, customer_id, customer_name, user,
        phone=None, email=None, address=None
    ):

        self.authorize_customer_access(user)

        customer = self.validate_customer_id(customer_id)

        customer.customer_name = self.validate_customer_name(customer_name)
        customer.phone = self.validate_phone(phone)
        customer.email = self.validate_email(email)
        customer.address = self.validate_address(address)

        return self.customer_repository.update_customer(customer)

    # ---------------- SEARCH CUSTOMER ----------------

    def get_customer_by_id(self, customer_id, user):

        self.authorize_customer_access(user)

        if isinstance(customer_id, bool) or not isinstance(customer_id, int):
            raise ValueError("Customer ID must be an integer.")

        if customer_id <= 0:
            raise ValueError("Customer ID must be greater than zero.")

        customer = self.customer_repository.get_by_id(customer_id)

        if customer is None:
            raise ValueError("Customer does not exist.")

        return customer

    # ---------------- VIEW ALL CUSTOMERS ----------------

    def get_all_customers(self, user):

        self.authorize_customer_access(user)

        return self.customer_repository.get_all()

    # ---------------- VIEW ACTIVE CUSTOMERS ----------------

    def get_active_customers(self, user):

        self.authorize_customer_access(user)

        return self.customer_repository.get_active_customers()

    # ---------------- DEACTIVATE CUSTOMER ----------------

    def deactivate_customer(self, customer_id, user):

        self.authorize_customer_access(user)

        customer = self.validate_customer_id(customer_id)

        return self.customer_repository.deactivate_customer(
            customer.customer_id
        )
