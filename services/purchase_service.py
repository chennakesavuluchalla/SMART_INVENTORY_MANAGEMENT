
from decimal import Decimal, InvalidOperation

from repositories.purchase_repository import PurchaseRepository
from repositories.product_repository import ProductRepository
from repositories.supplier_repository import SupplierRepository
from repositories.user_repository import UserRepository


class PurchaseService:

    def __init__(self):
        self.user_repository = UserRepository()
        self.purchase_repository = PurchaseRepository()
        self.product_repository = ProductRepository()
        self.supplier_repository = SupplierRepository()

    # --------------------------------
    # USER VALIDATION
    # --------------------------------

    def validate_user(self, user_id):

        if (
            isinstance(user_id, bool)
            or not isinstance(user_id, int)
            or user_id <= 0
        ):
            raise ValueError("Invalid user ID.")

        user = self.user_repository.get_by_id(user_id)

        if user is None:
            raise ValueError("User does not exist.")

        if not user.is_account_active():
            raise PermissionError("User account is inactive.")

        return user

    # --------------------------------
    # PURCHASE AUTHORIZATION
    # --------------------------------

    def authorize_purchase_access(self, user):

        if user is None or not hasattr(user, "user_id"):
            raise PermissionError(
                "Access denied. User not authenticated."
            )

        # Always retrieve the current account and role from the database.
        authenticated_user = self.validate_user(user.user_id)

        if not (
            authenticated_user.is_admin()
            or authenticated_user.is_manager()
        ):
            raise PermissionError(
                "Access denied. Only ADMIN and MANAGER can manage purchases."
            )

        return authenticated_user

    # --------------------------------
    # SUPPLIER VALIDATION
    # --------------------------------

    def validate_supplier(self, supplier_id):

        if (
            isinstance(supplier_id, bool)
            or not isinstance(supplier_id, int)
            or supplier_id <= 0
        ):
            raise ValueError("Invalid supplier ID.")

        supplier = self.supplier_repository.get_by_id(supplier_id)

        if supplier is None:
            raise ValueError("Supplier does not exist.")

        if not supplier.is_supplier_active():
            raise ValueError("Supplier is inactive.")

        return supplier

    # --------------------------------
    # PRODUCT VALIDATION
    # --------------------------------

    def validate_product(self, product_id):

        if (
            isinstance(product_id, bool)
            or not isinstance(product_id, int)
            or product_id <= 0
        ):
            raise ValueError("Invalid product ID.")

        product = self.product_repository.get_by_id(product_id)

        if product is None:
            raise ValueError("Product does not exist.")

        if not product.is_product_active():
            raise ValueError("Product is inactive.")

        return product

    # --------------------------------
    # PURCHASE ITEM VALIDATION
    # --------------------------------

    def validate_purchase_items(self, items):

        if not isinstance(items, list) or not items:
            raise ValueError(
                "Purchase must contain at least one item."
            )

        for item in items:

            if not isinstance(item, dict):
                raise ValueError(
                    "Each purchase item must be a dictionary."
                )

            if "product_id" not in item:
                raise ValueError("Product ID is required.")

            if "quantity" not in item:
                raise ValueError("Quantity is required.")

            if "unit_cost" not in item:
                raise ValueError("Unit cost is required.")

            self.validate_product(item["product_id"])

            quantity = item["quantity"]

            if (
                isinstance(quantity, bool)
                or not isinstance(quantity, int)
                or quantity <= 0
            ):
                raise ValueError(
                    "Quantity must be a positive integer."
                )

            try:
                unit_cost = Decimal(str(item["unit_cost"]))

            except (InvalidOperation, ValueError, TypeError):
                raise ValueError("Invalid purchase unit cost.")

            if not unit_cost.is_finite() or unit_cost <= 0:
                raise ValueError(
                    "Unit cost must be greater than zero."
                )

        return True

    # --------------------------------
    # CREATE PURCHASE
    # --------------------------------

    def create_purchase(self, supplier_id, user_id, items, notes=None):

        authenticated_user = self.authorize_purchase_access(
            self.validate_user(user_id)
        )

        self.validate_supplier(supplier_id)
        self.validate_purchase_items(items)

        purchase_id = self.purchase_repository.create_purchase(
            supplier_id,
            authenticated_user.user_id,
            items,
            notes
        )

        print("Purchase created successfully!")

        return purchase_id

    # --------------------------------
    # GET PURCHASE BY ID
    # --------------------------------

    def get_purchase_by_id(self, purchase_id, user):

        self.authorize_purchase_access(user)

        if (
            isinstance(purchase_id, bool)
            or not isinstance(purchase_id, int)
            or purchase_id <= 0
        ):
            raise ValueError("Invalid purchase ID.")

        purchase = self.purchase_repository.get_by_id(purchase_id)

        if purchase is None:
            raise ValueError("Purchase not found.")

        return purchase

    # --------------------------------
    # GET ALL PURCHASES
    # --------------------------------

    def get_all_purchases(self, user):

        self.authorize_purchase_access(user)

        return self.purchase_repository.get_all()

    # --------------------------------
    # GET PURCHASES BY SUPPLIER
    # --------------------------------

    def get_purchases_by_supplier(self, supplier_id, user):

        self.authorize_purchase_access(user)

        self.validate_supplier(supplier_id)

        return self.purchase_repository.get_by_supplier(supplier_id)

    # --------------------------------
    # GET PURCHASES BY STATUS
    # --------------------------------

    def get_purchases_by_status(self, status, user):

        self.authorize_purchase_access(user)

        allowed_statuses = (
            "PENDING",
            "COMPLETED",
            "CANCELLED"
        )

        if status not in allowed_statuses:
            raise ValueError("Invalid purchase status.")

        return self.purchase_repository.get_by_status(status)

    # --------------------------------
    # CANCEL PURCHASE
    # --------------------------------

    def cancel_purchase(self, purchase_id, user):

        authenticated_user = self.authorize_purchase_access(user)

        purchase = self.get_purchase_by_id(
            purchase_id,
            authenticated_user
        )

        if purchase.status == "CANCELLED":
            raise ValueError("Purchase is already cancelled.")

        if purchase.status == "COMPLETED":
            raise ValueError(
                "Completed purchases cannot be cancelled without reversing stock."
            )

        return self.purchase_repository.delete_purchase(purchase_id)
