
import json
from decimal import Decimal

from db_connection import get_connection
from models.sales_return import SalesReturn


class SalesReturnRepository:

    def _convert_to_model(self, row):
        if row is None:
            return None

        return SalesReturn(
            return_id=row["return_id"],
            sale_id=row["sale_id"],
            user_id=row["user_id"],
            return_date=row["return_date"],
            total_refund=row["total_refund"],
            refund_method=row["refund_method"],
            status=row["status"],
            reason=row["reason"],
            notes=row["notes"]
        )

    def get_by_id(self, return_id):
        connection = None
        cursor = None

        try:
            connection = get_connection()
            cursor = connection.cursor(dictionary=True)

            cursor.execute(
                """
                SELECT *
                FROM sales_returns
                WHERE return_id = %s
                """,
                (return_id,)
            )

            row = cursor.fetchone()
            return self._convert_to_model(row)

        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()

    def get_all(self):
        connection = None
        cursor = None

        try:
            connection = get_connection()
            cursor = connection.cursor(dictionary=True)

            cursor.execute(
                """
                SELECT *
                FROM sales_returns
                ORDER BY return_date DESC
                """
            )

            rows = cursor.fetchall()

            return [
                self._convert_to_model(row)
                for row in rows
            ]

        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()

    def process_return(
        self,
        sale_id,
        user_id,
        items,
        refund_method,
        reason=None,
        notes=None
    ):

        # Validate Sale ID
        if (
            isinstance(sale_id, bool)
            or not isinstance(sale_id, int)
            or sale_id <= 0
        ):
            raise ValueError("Invalid Sale ID.")

        # Validate User ID
        if (
            isinstance(user_id, bool)
            or not isinstance(user_id, int)
            or user_id <= 0
        ):
            raise ValueError("Invalid User ID.")

        # Validate return items
        if not isinstance(items, list) or not items:
            raise ValueError("Return items can't be empty.")

        seen_sale_item_ids = set()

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

            if sale_item_id in seen_sale_item_ids:
                raise ValueError("Duplicate Sale Item ID.")

            seen_sale_item_ids.add(sale_item_id)

            if (
                isinstance(quantity, bool)
                or not isinstance(quantity, int)
                or quantity <= 0
            ):
                raise ValueError("Invalid return quantity.")

        # Validate refund method
        if not isinstance(refund_method, str):
            raise ValueError("Invalid refund method.")

        refund_method = refund_method.strip().upper()

        allowed_methods = (
            "CASH",
            "CARD",
            "UPI",
            "BANK_TRANSFER"
        )

        if refund_method not in allowed_methods:
            raise ValueError("Invalid refund method.")

        connection = None
        cursor = None

        try:
            connection = get_connection()
            cursor = connection.cursor(dictionary=True)

            connection.start_transaction()

            # Lock the sale record
            cursor.execute(
                """
                SELECT sale_id, status
                FROM sales
                WHERE sale_id = %s
                FOR UPDATE
                """,
                (sale_id,)
            )

            sale = cursor.fetchone()

            if sale is None:
                raise ValueError("Sale doesn't exist.")

            if sale["status"] != "COMPLETED":
                raise ValueError(
                    "Only completed sales can be returned."
                )

            # Create sales return header
            cursor.execute(
                """
                INSERT INTO sales_returns
                (
                    sale_id,
                    user_id,
                    total_refund,
                    refund_method,
                    status,
                    reason,
                    notes
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                """,
                (
                    sale_id,
                    user_id,
                    Decimal("0.00"),
                    refund_method,
                    "COMPLETED",
                    reason,
                    notes
                )
            )

            return_id = cursor.lastrowid
            total_refund = Decimal("0.00")

            # Process individual returned items
            for item in items:

                sale_item_id = item["sale_item_id"]
                quantity = item["quantity"]

                # Retrieve original sale item and previous returns
                cursor.execute(
                    """
                    SELECT
                        si.sale_item_id,
                        si.product_id,
                        si.quantity,
                        si.unit_price,

                        COALESCE(
                            (
                                SELECT SUM(sri.quantity)
                                FROM sales_return_items sri
                                JOIN sales_returns sr
                                    ON sri.return_id = sr.return_id
                                WHERE sri.sale_item_id = si.sale_item_id
                                AND sr.status = 'COMPLETED'
                            ),
                            0
                        ) AS already_returned

                    FROM sale_items si

                    WHERE si.sale_item_id = %s
                    AND si.sale_id = %s

                    FOR UPDATE
                    """,
                    (sale_item_id, sale_id)
                )

                sale_item = cursor.fetchone()

                if sale_item is None:
                    raise ValueError(
                        "Sale Item does not belong to this sale."
                    )

                remaining_quantity = (
                    sale_item["quantity"]
                    - sale_item["already_returned"]
                )

                if quantity > remaining_quantity:
                    raise ValueError(
                        f"Cannot return {quantity} units. "
                        f"Only {remaining_quantity} units "
                        "remain returnable."
                    )

                product_id = sale_item["product_id"]

                unit_price = Decimal(
                    str(sale_item["unit_price"])
                )

                subtotal = unit_price * quantity

                # Lock product stock
                cursor.execute(
                    """
                    SELECT quantity_in_stock
                    FROM products
                    WHERE product_id = %s
                    FOR UPDATE
                    """,
                    (product_id,)
                )

                product = cursor.fetchone()

                if product is None:
                    raise ValueError(
                        "Product does not exist."
                    )

                # Insert returned item
                cursor.execute(
                    """
                    INSERT INTO sales_return_items
                    (
                        return_id,
                        sale_item_id,
                        product_id,
                        quantity,
                        unit_price
                    )
                    VALUES (%s, %s, %s, %s, %s)
                    """,
                    (
                        return_id,
                        sale_item_id,
                        product_id,
                        quantity,
                        unit_price
                    )
                )

                # Restore product stock
                cursor.execute(
                    """
                    UPDATE products
                    SET quantity_in_stock =
                        quantity_in_stock + %s
                    WHERE product_id = %s
                    """,
                    (quantity, product_id)
                )

                # Record stock movement
                cursor.execute(
                    """
                    INSERT INTO stock_movements
                    (
                        product_id,
                        user_id,
                        movement_type,
                        quantity,
                        reference_id,
                        notes
                    )
                    VALUES (%s, %s, %s, %s, %s, %s)
                    """,
                    (
                        product_id,
                        user_id,
                        "RETURN",
                        quantity,
                        return_id,
                        f"Sales Return ID: {return_id}"
                    )
                )

                total_refund += subtotal

            # Update total refund
            cursor.execute(
                """
                UPDATE sales_returns
                SET total_refund = %s
                WHERE return_id = %s
                """,
                (total_refund, return_id)
            )

            # Check whether the entire sale has been returned
            cursor.execute(
                """
                SELECT
                    COALESCE(SUM(si.quantity), 0) AS total_sold,
                    COALESCE(
                        SUM(r.returned_quantity), 0
                    ) AS total_returned

                FROM sale_items si

                LEFT JOIN (
                    SELECT
                        sri.sale_item_id,
                        SUM(sri.quantity) AS returned_quantity

                    FROM sales_return_items sri

                    JOIN sales_returns sr
                        ON sri.return_id = sr.return_id

                    WHERE sr.sale_id = %s
                    AND sr.status = 'COMPLETED'

                    GROUP BY sri.sale_item_id

                ) r
                    ON si.sale_item_id = r.sale_item_id

                WHERE si.sale_id = %s
                """,
                (sale_id, sale_id)
            )

            return_summary = cursor.fetchone()

            if (
                return_summary["total_sold"] > 0
                and return_summary["total_returned"]
                >= return_summary["total_sold"]
            ):

                cursor.execute(
                    """
                    UPDATE sales
                    SET status = 'REFUNDED'
                    WHERE sale_id = %s
                    """,
                    (sale_id,)
                )

                sale_status = "REFUNDED"

            else:
                sale_status = "COMPLETED"

            # Prepare audit information
            audit_data = {
                "sale_id": sale_id,
                "return_id": return_id,
                "total_refund": str(total_refund),
                "refund_method": refund_method,
                "status": "COMPLETED",
                "sale_status": sale_status,
                "reason": reason,
                "notes": notes,
                "items": items
            }

            # Insert audit log in the same transaction
            cursor.execute(
                """
                INSERT INTO audit_logs
                (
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
                    "PROCESS_SALES_RETURN",
                    "sales_returns",
                    return_id,
                    None,
                    json.dumps(audit_data)
                )
            )

            # Commit the complete transaction
            connection.commit()

            return return_id

        except Exception:
            if connection:
                connection.rollback()
            raise

        finally:
            if cursor:
                cursor.close()

            if connection:
                connection.close()
