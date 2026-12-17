
from repositories.sales_return_repository import SalesReturnRepository
from repositories.user_repository import UserRepository


class SalesReturnService:

    def __init__(self):
        self.return_repository = SalesReturnRepository()
        self.user_repository = UserRepository()

    # Validate Sale ID
    def validate_sale_id(self, sale_id):

        if (
            isinstance(sale_id, bool)
            or not isinstance(sale_id, int)
            or sale_id <= 0
        ):
            raise ValueError("Invalid Sale ID.")

    # Validate active user
    def validate_user(self, user_id):

        if (
            isinstance(user_id, bool)
            or not isinstance(user_id, int)
            or user_id <= 0
        ):
            raise ValueError("Invalid User ID.")

        user = self.user_repository.get_by_id(user_id)

        if user is None:
            raise ValueError("User does not exist.")

        if not user.is_account_active():
            raise ValueError("User account is inactive.")

        return user

    # Authorize sales return access
    def authorize_return_access(self, user):

        if user is None or not hasattr(user, "user_id"):
            raise PermissionError("Access denied. User not authenticated.")

        authenticated_user = self.validate_user(user.user_id)

        if not (
            authenticated_user.is_admin()
            or authenticated_user.is_manager()
        ):
            raise PermissionError(
                "Access denied. Only ADMIN and MANAGER can manage sales returns."
            )

        return authenticated_user

    # Validate returned items
    def validate_items(self, items):

        if not isinstance(items, list) or not items:
            raise ValueError("Return items cannot be empty.")

        seen_items = set()
        validated_items = []

        for item in items:

            if not isinstance(item, dict):
                raise ValueError("Invalid return item.")

            sale_item_id = item.get("sale_item_id")
            quantity = item.get("quantity")

            if (
                isinstance(sale_item_id, bool)
                or not isinstance(sale_item_id, int)
                or sale_item_id <= 0
            ):
                raise ValueError("Invalid Sale Item ID.")

            if (
                isinstance(quantity, bool)
                or not isinstance(quantity, int)
                or quantity <= 0
            ):
                raise ValueError("Invalid return quantity.")

            if sale_item_id in seen_items:
                raise ValueError("Duplicate Sale Item ID.")

            seen_items.add(sale_item_id)

            validated_items.append({
                "sale_item_id": sale_item_id,
                "quantity": quantity
            })

        return validated_items

    # Validate refund method
    def validate_refund_method(self, refund_method):

        if not isinstance(refund_method, str):
            raise ValueError("Invalid refund method.")

        refund_method = refund_method.strip().upper()

        allowed_methods = {
            "CASH",
            "CARD",
            "UPI",
            "BANK_TRANSFER"
        }

        if refund_method not in allowed_methods:
            raise ValueError("Invalid refund method.")

        return refund_method

    # Process sales return
    def process_return(
        self,
        sale_id,
        user_id,
        items,
        refund_method,
        reason=None,
        notes=None
    ):

        self.validate_sale_id(sale_id)

        authenticated_user = self.authorize_return_access(
            self.user_repository.get_by_id(user_id)
        )

        items = self.validate_items(items)

        refund_method = self.validate_refund_method(
            refund_method
        )

        return_id = self.return_repository.process_return(
            sale_id,
            authenticated_user.user_id,
            items,
            refund_method,
            reason,
            notes
        )

        return return_id

    # Search return by ID
    def get_return_by_id(self, return_id, user):

        self.authorize_return_access(user)

        if (
            isinstance(return_id, bool)
            or not isinstance(return_id, int)
            or return_id <= 0
        ):
            raise ValueError("Invalid Return ID.")

        sales_return = self.return_repository.get_by_id(
            return_id
        )

        if sales_return is None:
            raise ValueError("Sales return does not exist.")

        return sales_return

    # View all returns
    def get_all_returns(self, user):

        self.authorize_return_access(user)

        return self.return_repository.get_all()
