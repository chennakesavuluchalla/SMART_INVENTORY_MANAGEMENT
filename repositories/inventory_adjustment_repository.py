
from decimal import Decimal

from db_connection import get_connection
from models.inventory_adjustment import InventoryAdjustment


class InventoryAdjustmentRepository:

    def _convert_to_model(self, row):
        if row is None:
            return None

        return InventoryAdjustment(
            adjustment_id=row["adjustment_id"],
            product_id=row["product_id"],
            user_id=row["user_id"],
            adjustment_type=row["adjustment_type"],
            quantity=row["quantity"],
            reason=row["reason"],
            notes=row["notes"],
            adjustment_date=row["adjustment_date"]
        )

    def get_by_id(self, adjustment_id):
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            cursor.execute(
                """
                SELECT *
                FROM inventory_adjustments
                WHERE adjustment_id = %s
                """,
                (adjustment_id,)
            )

            row = cursor.fetchone()
            return self._convert_to_model(row)

        finally:
            cursor.close()
            connection.close()

    def get_all(self):
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            cursor.execute(
                """
                SELECT *
                FROM inventory_adjustments
                ORDER BY adjustment_date DESC, adjustment_id DESC
                """
            )

            rows = cursor.fetchall()
            return [self._convert_to_model(row) for row in rows]

        finally:
            cursor.close()
            connection.close()

    def create_adjustment(
        self,
        product_id,
        user_id,
        adjustment_type,
        quantity,
        reason,
        notes=None
    ):
        if (
            isinstance(product_id, bool)
            or not isinstance(product_id, int)
            or product_id <= 0
        ):
            raise ValueError("Invalid product ID.")

        if (
            isinstance(user_id, bool)
            or not isinstance(user_id, int)
            or user_id <= 0
        ):
            raise ValueError("Invalid user ID.")

        if adjustment_type not in ("INCREASE", "DECREASE"):
            raise ValueError("Invalid adjustment type.")

        if (
            isinstance(quantity, bool)
            or not isinstance(quantity, int)
            or quantity <= 0
        ):
            raise ValueError("Quantity must be a positive integer.")

        if not isinstance(reason, str) or not reason.strip():
            raise ValueError("Reason is required.")

        if len(reason.strip()) > 255:
            raise ValueError("Reason cannot exceed 255 characters.")

        if notes is not None and not isinstance(notes, str):
            raise ValueError("Notes must be text.")

        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            connection.start_transaction()

            # Lock product row to prevent concurrent stock changes.
            cursor.execute(
                """
                SELECT product_id, product_name, quantity_in_stock
                FROM products
                WHERE product_id = %s
                FOR UPDATE
                """,
                (product_id,)
            )

            product = cursor.fetchone()

            if product is None:
                raise ValueError("Product not found.")

            old_stock = product["quantity_in_stock"]

            if adjustment_type == "INCREASE":
                new_stock = old_stock + quantity
            else:
                if quantity > old_stock:
                    raise ValueError(
                        "Insufficient stock for this decrease."
                    )

                new_stock = old_stock - quantity

            # Update product stock.
            cursor.execute(
                """
                UPDATE products
                SET quantity_in_stock = %s
                WHERE product_id = %s
                """,
                (new_stock, product_id)
            )

            # Insert inventory adjustment.
            cursor.execute(
                """
                INSERT INTO inventory_adjustments (
                    product_id,
                    user_id,
                    adjustment_type,
                    quantity,
                    reason,
                    notes
                )
                VALUES (%s, %s, %s, %s, %s, %s)
                """,
                (
                    product_id,
                    user_id,
                    adjustment_type,
                    quantity,
                    reason.strip(),
                    notes
                )
            )

            adjustment_id = cursor.lastrowid

            # Record stock movement.
            movement_quantity = (
                quantity if adjustment_type == "INCREASE"
                else -quantity
            )

            cursor.execute(
                """
                INSERT INTO stock_movements (
                    product_id,
                    user_id,
                    movement_type,
                    quantity,
                    reference_id,
                    notes
                )
                VALUES (%s, %s, 'ADJUSTMENT', %s, %s, %s)
                """,
                (
                    product_id,
                    user_id,
                    movement_quantity,
                    adjustment_id,
                    reason.strip()
                )
            )

            # Record audit log.
            old_values = {
                "quantity_in_stock": old_stock
            }

            new_values = {
                "adjustment_id": adjustment_id,
                "product_id": product_id,
                "adjustment_type": adjustment_type,
                "quantity": quantity,
                "quantity_in_stock": new_stock,
                "reason": reason.strip(),
                "notes": notes
            }

            import json

            cursor.execute(
                """
                INSERT INTO audit_logs (
                    user_id,
                    action,
                    table_name,
                    record_id,
                    old_values,
                    new_values
                )
                VALUES (%s, %s, %s, %s, %s, %s)
                """,
                (
                    user_id,
                    "ADJUST_INVENTORY",
                    "inventory_adjustments",
                    adjustment_id,
                    json.dumps(old_values),
                    json.dumps(new_values)
                )
            )

            connection.commit()

            return adjustment_id

        except Exception:
            connection.rollback()
            raise

        finally:
            cursor.close()
            connection.close()
