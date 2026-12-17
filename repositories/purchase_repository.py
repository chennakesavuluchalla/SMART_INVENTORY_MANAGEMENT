from db_connection import get_connection
from models.purchase import Purchase
from decimal import Decimal, InvalidOperation


class PurchaseRepository:

    def __init__(self):
        #print("Purchase Repository initialized successfully!")
        pass


    def get_by_id(self, purchase_id):

        connection = get_connection()

        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT *
            FROM purchases
            WHERE purchase_id = %s
        """

        cursor.execute(query, (purchase_id,))

        row = cursor.fetchone()

        cursor.close()
        connection.close()

        if row:
            return Purchase(
                purchase_id=row["purchase_id"],
                supplier_id=row["supplier_id"],
                user_id=row["user_id"],
                purchase_date=row["purchase_date"],
                total_amount=row["total_amount"],
                status=row["status"],
                notes=row["notes"]
            )

        return None



    def get_all(self):

        connection = get_connection()

        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT *
            FROM purchases
            ORDER BY purchase_id
        """

        cursor.execute(query)

        rows = cursor.fetchall()

        purchases = []

        for row in rows:
            purchase = Purchase(
                purchase_id=row["purchase_id"],
                supplier_id=row["supplier_id"],
                user_id=row["user_id"],
                purchase_date=row["purchase_date"],
                total_amount=row["total_amount"],
                status=row["status"],
                notes=row["notes"]
            )

            purchases.append(purchase)

        cursor.close()
        connection.close()

        return purchases


    def add_purchase(self, purchase):

        connection = get_connection()
        cursor = connection.cursor()

        query = """
            INSERT INTO purchases (
                supplier_id,
                user_id,
                total_amount,
                status,
                notes
            )
            VALUES (%s, %s, %s, %s, %s)
        """

        values = (
            purchase.supplier_id,
            purchase.user_id,
            purchase.total_amount,
            purchase.status,
            purchase.notes
        )

        cursor.execute(query, values)

        connection.commit()

        purchase_id = cursor.lastrowid

        cursor.close()
        connection.close()

        return purchase_id




    def get_by_supplier(self, supplier_id):

        connection = get_connection()

        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT *
            FROM purchases
            WHERE supplier_id = %s
            ORDER BY purchase_id
        """

        cursor.execute(query, (supplier_id,))

        rows = cursor.fetchall()

        purchases = []

        for row in rows:
            purchase = Purchase(
                purchase_id=row["purchase_id"],
                supplier_id=row["supplier_id"],
                user_id=row["user_id"],
                purchase_date=row["purchase_date"],
                total_amount=row["total_amount"],
                status=row["status"],
                notes=row["notes"]
            )

            purchases.append(purchase)

        cursor.close()
        connection.close()

        return purchases



    def get_by_status(self, status):

        connection = get_connection()

        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT *
            FROM purchases
            WHERE status = %s
            ORDER BY purchase_id
        """

        cursor.execute(query, (status,))

        rows = cursor.fetchall()

        purchases = []

        for row in rows:
            purchase = Purchase(
                purchase_id=row["purchase_id"],
                supplier_id=row["supplier_id"],
                user_id=row["user_id"],
                purchase_date=row["purchase_date"],
                total_amount=row["total_amount"],
                status=row["status"],
                notes=row["notes"]
            )

            purchases.append(purchase)

        cursor.close()
        connection.close()

        return purchases





    def update_status(self, purchase_id, status):

        if isinstance(purchase_id, bool) or not isinstance(purchase_id, int) or purchase_id <= 0:
            raise ValueError("Invalid purchase ID.")

        allowed_statuses = ("PENDING", "COMPLETED", "CANCELLED")

        if status not in allowed_statuses:
            raise ValueError("Invalid purchase status.")

        connection = get_connection()

        if connection is None:
            raise RuntimeError("Database connection failed.")

        cursor = None

        try:
            cursor = connection.cursor(dictionary=True)

            connection.start_transaction()

            cursor.execute(
                """
                SELECT status
                FROM purchases
                WHERE purchase_id = %s
                FOR UPDATE
                """,
                (purchase_id,)
            )

            purchase = cursor.fetchone()

            if purchase is None:
                raise ValueError("Purchase not found.")

            current_status = purchase["status"]

            if current_status == "COMPLETED" and status == "CANCELLED":
                raise ValueError(
                    "Completed purchases cannot be cancelled without reversing stock."
                )

            if current_status == "CANCELLED":
                raise ValueError("Cancelled purchases cannot be modified.")

            cursor.execute(
                """
                UPDATE purchases
                SET status = %s
                WHERE purchase_id = %s
                """,
                (status, purchase_id)
            )

            affected_rows = cursor.rowcount

            connection.commit()

            return affected_rows

        except Exception:
            connection.rollback()
            raise

        finally:
            if cursor is not None:
                cursor.close()

            connection.close()


    def delete_purchase(self, purchase_id):

        return self.update_status(purchase_id, "CANCELLED")
    
   
    def create_purchase(self, supplier_id, user_id, items, notes=None):

        if isinstance(supplier_id, bool) or not isinstance(supplier_id, int) or supplier_id <= 0:
            raise ValueError("Invalid supplier ID.")

        if isinstance(user_id, bool) or not isinstance(user_id, int) or user_id <= 0:
            raise ValueError("Invalid user ID.")

        if not isinstance(items, list) or not items:
            raise ValueError("A purchase must contain at least one item.")

        # Validate all items before starting the transaction
        validated_items = []

        for item in items:

            if not isinstance(item, dict):
                raise ValueError("Each purchase item must be a dictionary.")

            if not all(key in item for key in ("product_id", "quantity", "unit_cost")):
                raise ValueError("Purchase item details are incomplete.")

            product_id = item["product_id"]
            quantity = item["quantity"]

            if isinstance(product_id, bool) or not isinstance(product_id, int) or product_id <= 0:
                raise ValueError("Invalid product ID.")

            if isinstance(quantity, bool) or not isinstance(quantity, int) or quantity <= 0:
                raise ValueError("Quantity must be a positive integer.")

            try:
                unit_cost = Decimal(str(item["unit_cost"]))
            except (InvalidOperation, ValueError, TypeError):
                raise ValueError("Invalid purchase unit cost.")

            if not unit_cost.is_finite() or unit_cost <= 0:
                raise ValueError("Unit cost must be greater than zero.")

            if unit_cost.as_tuple().exponent < -2:
                raise ValueError("Unit cost cannot have more than two decimal places.")

            validated_items.append({
                "product_id": product_id,
                "quantity": quantity,
                "unit_cost": unit_cost
            })

        connection = get_connection()

        if connection is None:
            raise RuntimeError("Database connection failed.")

        cursor = None

        try:
            cursor = connection.cursor(dictionary=True)

            connection.start_transaction()

            total_amount = Decimal("0.00")

            # Create purchase header
            cursor.execute(
                """
                INSERT INTO purchases
                (supplier_id, user_id, total_amount, status, notes)
                VALUES (%s, %s, %s, %s, %s)
                """,
                (supplier_id, user_id, Decimal("0.00"), "COMPLETED", notes)
            )

            purchase_id = cursor.lastrowid

            for item in validated_items:

                product_id = item["product_id"]
                quantity = item["quantity"]
                unit_cost = item["unit_cost"]

                # Lock product row
                cursor.execute(
                    """
                    SELECT quantity_in_stock, is_active
                    FROM products
                    WHERE product_id = %s
                    FOR UPDATE
                    """,
                    (product_id,)
                )

                product = cursor.fetchone()

                if product is None or not product["is_active"]:
                    raise ValueError(
                        f"Product ID {product_id} does not exist or is inactive."
                    )

                subtotal = unit_cost * quantity
                total_amount += subtotal

                # Insert purchase item
                cursor.execute(
                    """
                    INSERT INTO purchase_items
                    (purchase_id, product_id, quantity, unit_cost)
                    VALUES (%s, %s, %s, %s)
                    """,
                    (purchase_id, product_id, quantity, unit_cost)
                )

                # Increase product stock
                cursor.execute(
                    """
                    UPDATE products
                    SET quantity_in_stock = quantity_in_stock + %s
                    WHERE product_id = %s
                    """,
                    (quantity, product_id)
                )

                # Record stock movement
                cursor.execute(
                    """
                    INSERT INTO stock_movements
                    (product_id, user_id, movement_type,
                     quantity, reference_id, notes)
                    VALUES (%s, %s, %s, %s, %s, %s)
                    """,
                    (
                        product_id,
                        user_id,
                        "PURCHASE",
                        quantity,
                        purchase_id,
                        f"Purchase ID: {purchase_id}"
                    )
                )

            # Update purchase total
            cursor.execute(
                """
                UPDATE purchases
                SET total_amount = %s
                WHERE purchase_id = %s
                """,
                (total_amount, purchase_id)
            )

            connection.commit()

            return purchase_id

        except Exception:
            connection.rollback()
            raise

        finally:
            if cursor is not None:
                cursor.close()

            connection.close()

