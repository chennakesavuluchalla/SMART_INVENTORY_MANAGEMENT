
from repositories.sale_repository import SaleRepository
from repositories.product_repository import ProductRepository
from repositories.user_repository import UserRepository
from repositories.customer_repository import CustomerRepository


class SaleService:

    def __init__(self):

        self.sale_repository = SaleRepository()
        self.product_repository = ProductRepository()
        self.user_repository = UserRepository()
        self.customer_repository = CustomerRepository()

    # --------------------------------
    # PAYMENT METHOD VALIDATION
    # --------------------------------

    def validate_payment_method(self, payment_method):

        allowed_methods = (
            "CASH",
            "CARD",
            "UPI",
            "BANK_TRANSFER"
        )

        if not isinstance(payment_method, str):
            raise ValueError("Payment method must be text.")

        payment_method = payment_method.strip().upper()

        if payment_method not in allowed_methods:
            raise ValueError(
                "Invalid payment method. Choose CASH, CARD, UPI, or BANK_TRANSFER."
            )

        return payment_method

    # --------------------------------
    # USER VALIDATION
    # --------------------------------

    def validate_user(self, user_id):

        if isinstance(user_id, bool) or not isinstance(user_id, int):
            raise ValueError("User ID must be an integer.")

        if user_id <= 0:
            raise ValueError("User ID must be greater than zero.")

        user = self.user_repository.get_by_id(user_id)

        if user is None:
            raise ValueError("User does not exist.")

        if not user.is_account_active():
            raise ValueError("User account is inactive.")

        return user

    # --------------------------------
    # SALES AUTHORIZATION
    # ADMIN, MANAGER, EMPLOYEE
    # --------------------------------

    def authorize_sales_access(self, user):

        if user is None:
            raise PermissionError(
                "Access denied. User not authenticated."
            )

        if not (
            user.is_admin()
            or user.is_manager()
            or user.is_employee()
        ):
            raise PermissionError(
                "Access denied. Invalid user role."
            )

    # --------------------------------
    # SALES VIEWING AUTHORIZATION
    # ADMIN AND MANAGER ONLY
    # --------------------------------

    def authorize_sales_view_access(self, user):

        if user is None:
            raise PermissionError(
                "Access denied. User not authenticated."
            )

        if not (user.is_admin() or user.is_manager()):
            raise PermissionError(
                "Access denied. Only ADMIN and MANAGER can view sales."
            )

    # --------------------------------
    # CUSTOMER VALIDATION
    # --------------------------------

    def validate_customer(self, customer_id):

        if customer_id is None:
            return None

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

    # --------------------------------
    # PRODUCT VALIDATION
    # --------------------------------

    def validate_product(self, product_id):

        if isinstance(product_id, bool) or not isinstance(product_id, int):
            raise ValueError("Product ID must be an integer.")

        if product_id <= 0:
            raise ValueError("Product ID must be greater than zero.")

        product = self.product_repository.get_by_id(product_id)

        if product is None:
            raise ValueError("Product does not exist.")

        if not product.is_product_active():
            raise ValueError("Product is inactive.")

        return product

    # --------------------------------
    # SALE ITEM VALIDATION
    # --------------------------------

    def validate_sale_items(self, items):

        if not isinstance(items, list) or not items:
            raise ValueError("Sale must contain at least one item.")

        validated_items = []

        for item in items:

            if not isinstance(item, dict):
                raise ValueError("Each sale item must be a dictionary.")

            if "product_id" not in item or "quantity" not in item:
                raise ValueError(
                    "Each item must contain product_id and quantity."
                )

            product_id = item["product_id"]
            quantity = item["quantity"]

            self.validate_product(product_id)

            if isinstance(quantity, bool) or not isinstance(quantity, int):
                raise ValueError("Quantity must be an integer.")

            if quantity <= 0:
                raise ValueError("Quantity must be greater than zero.")

            validated_items.append({
                "product_id": product_id,
                "quantity": quantity
            })

        return validated_items

    # --------------------------------
    # CREATE SALE
    # ADMIN, MANAGER, EMPLOYEE
    # --------------------------------

    def create_sale(self, customer_id, user_id, items, payment_method, notes=None):

        authenticated_user = self.validate_user(user_id)

        self.authorize_sales_access(authenticated_user)

        self.validate_customer(customer_id)

        validated_items = self.validate_sale_items(items)

        payment_method = self.validate_payment_method(payment_method)

        sale_id = self.sale_repository.create_sale(
            customer_id,
            authenticated_user.user_id,
            validated_items,
            payment_method,
            notes
        )

        print("\nSale created successfully!")
        print("Sale ID:", sale_id)

        return sale_id

    # --------------------------------
    # GET SALE BY ID
    # ADMIN AND MANAGER ONLY
    # --------------------------------

    def get_sale_by_id(self, sale_id, user):

        authenticated_user = self.validate_user(user.user_id)

        self.authorize_sales_view_access(authenticated_user)

        if isinstance(sale_id, bool) or not isinstance(sale_id, int):
            raise ValueError("Sale ID must be an integer.")

        if sale_id <= 0:
            raise ValueError("Sale ID must be greater than zero.")

        sale = self.sale_repository.get_by_id(sale_id)

        if sale is None:
            raise ValueError("Sale does not exist.")

        return sale

    # --------------------------------
    # GET ALL SALES
    # ADMIN AND MANAGER ONLY
    # --------------------------------

    def get_all_sales(self, user):

        authenticated_user = self.validate_user(user.user_id)

        self.authorize_sales_view_access(authenticated_user)

        return self.sale_repository.get_all()

    # --------------------------------
    # GET SALES BY CUSTOMER
    # ADMIN AND MANAGER ONLY
    # --------------------------------

    def get_sales_by_customer(self, customer_id, user):

        authenticated_user = self.validate_user(user.user_id)

        self.authorize_sales_view_access(authenticated_user)

        if isinstance(customer_id, bool) or not isinstance(customer_id, int):
            raise ValueError("Customer ID must be an integer.")

        if customer_id <= 0:
            raise ValueError("Customer ID must be greater than zero.")

        customer = self.customer_repository.get_by_id(customer_id)

        if customer is None:
            raise ValueError("Customer does not exist.")

        # Inactive customers are allowed for historical sales searches.
        return self.sale_repository.get_by_customer(customer_id)

    # --------------------------------
    # GET SALES BY STATUS
    # ADMIN AND MANAGER ONLY
    # --------------------------------

    def get_sales_by_status(self, status, user):

        authenticated_user = self.validate_user(user.user_id)

        self.authorize_sales_view_access(authenticated_user)

        allowed_statuses = (
            "COMPLETED",
            "CANCELLED",
            "REFUNDED"
        )

        if not isinstance(status, str):
            raise ValueError("Sale status must be text.")

        status = status.strip().upper()

        if status not in allowed_statuses:
            raise ValueError(
                "Invalid sale status. Choose COMPLETED, CANCELLED, or REFUNDED."
            )

        return self.sale_repository.get_by_status(status)
