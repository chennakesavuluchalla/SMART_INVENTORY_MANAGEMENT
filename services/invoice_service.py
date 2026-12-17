
from repositories.invoice_repository import InvoiceRepository
from repositories.user_repository import UserRepository


class InvoiceService:

    def __init__(self):

        self.invoice_repository = InvoiceRepository()
        self.user_repository = UserRepository()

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
    # INVOICE AUTHORIZATION
    # ADMIN AND MANAGER ONLY
    # --------------------------------

    def authorize_invoice_access(self, user):

        if user is None:
            raise PermissionError(
                "Access denied. User not authenticated."
            )

        if not (user.is_admin() or user.is_manager()):
            raise PermissionError(
                "Access denied. Only ADMIN and MANAGER can access invoices."
            )

    # --------------------------------
    # GET INVOICE
    # ADMIN AND MANAGER ONLY
    # --------------------------------

    def get_invoice(self, sale_id, user):

        authenticated_user = self.validate_user(user.user_id)

        self.authorize_invoice_access(authenticated_user)

        if (
            isinstance(sale_id, bool)
            or not isinstance(sale_id, int)
            or sale_id <= 0
        ):
            raise ValueError("Invalid Sale ID.")

        invoice_data = self.invoice_repository.get_invoice_data(sale_id)

        if invoice_data is None:
            raise ValueError("Invoice does not exist for this Sale ID.")

        if invoice_data["sale"]["status"] != "COMPLETED":
            raise ValueError(
                "Invoice can only be generated for completed sales."
            )

        if not invoice_data["items"]:
            raise ValueError("No items found for this invoice.")

        return invoice_data
