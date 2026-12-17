
from repositories.inventory_adjustment_repository import (
    InventoryAdjustmentRepository
)

from repositories.user_repository import UserRepository


class InventoryAdjustmentService:

    def __init__(self):
        self.adjustment_repository = InventoryAdjustmentRepository()
        self.user_repository = UserRepository()

    # ---------------- USER VALIDATION ----------------

    def validate_user(self, user_id):

        if (
            isinstance(user_id, bool)
            or not isinstance(user_id, int)
            or user_id <= 0
        ):
            raise ValueError("Invalid user ID.")

        user = self.user_repository.get_by_id(user_id)

        if user is None:
            raise ValueError("User not found.")

        if not user.is_active:
            raise ValueError("User account is inactive.")

        if user.role not in ("ADMIN", "MANAGER"):
            raise PermissionError(
                "Only ADMIN and MANAGER can adjust inventory."
            )

        return user

    # ---------------- USER AUTHORIZATION ----------------

    def authorize_user(self, user):

        if user is None or not hasattr(user, "user_id"):
            raise PermissionError(
                "Access denied. User not authenticated."
            )

        return self.validate_user(user.user_id)

    # ---------------- CREATE ADJUSTMENT ----------------

    def create_adjustment(
        self,
        product_id,
        user_id,
        adjustment_type,
        quantity,
        reason,
        notes=None
    ):

        self.validate_user(user_id)

        if (
            isinstance(product_id, bool)
            or not isinstance(product_id, int)
            or product_id <= 0
        ):
            raise ValueError("Invalid product ID.")

        if adjustment_type not in ("INCREASE", "DECREASE"):
            raise ValueError("Invalid adjustment type.")

        if (
            isinstance(quantity, bool)
            or not isinstance(quantity, int)
            or quantity <= 0
        ):
            raise ValueError(
                "Quantity must be a positive integer."
            )

        if not isinstance(reason, str) or not reason.strip():
            raise ValueError("Reason is required.")

        if len(reason.strip()) > 255:
            raise ValueError(
                "Reason cannot exceed 255 characters."
            )

        if notes is not None and not isinstance(notes, str):
            raise ValueError("Notes must be text.")

        return self.adjustment_repository.create_adjustment(
            product_id=product_id,
            user_id=user_id,
            adjustment_type=adjustment_type,
            quantity=quantity,
            reason=reason,
            notes=notes
        )

    # ---------------- SEARCH ADJUSTMENT ----------------

    def get_adjustment_by_id(self, adjustment_id, user):

        self.authorize_user(user)

        if (
            isinstance(adjustment_id, bool)
            or not isinstance(adjustment_id, int)
            or adjustment_id <= 0
        ):
            raise ValueError("Invalid adjustment ID.")

        return self.adjustment_repository.get_by_id(
            adjustment_id
        )

    # ---------------- VIEW ALL ADJUSTMENTS ----------------

    def get_all_adjustments(self, user):

        self.authorize_user(user)

        return self.adjustment_repository.get_all()
