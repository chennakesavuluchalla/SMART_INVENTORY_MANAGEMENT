
from db_connection import get_connection
from models.sale import Sale
from decimal import Decimal


class SaleRepository:

    def __init__(self):
        pass

    # Get sale by ID
    def get_by_id(self, sale_id):

        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            query = """
                SELECT *
                FROM sales
                WHERE sale_id = %s
            """

            cursor.execute(query, (sale_id,))
            row = cursor.fetchone()

            if row is None:
                return None

            return Sale(
                row["sale_id"],
                row["customer_id"],
                row["user_id"],
                row["sale_date"],
                row["total_amount"],
                row["payment_method"],
                row["status"],
                row["notes"]
            )

        finally:
            cursor.close()
            connection.close()

    # Get all sales
    def get_all(self):

        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            query = """
                SELECT *
                FROM sales
                ORDER BY sale_id DESC
            """

            cursor.execute(query)
            rows = cursor.fetchall()

            sales = []

            for row in rows:
                sale = Sale(
                    row["sale_id"],
                    row["customer_id"],
                    row["user_id"],
                    row["sale_date"],
                    row["total_amount"],
                    row["payment_method"],
                    row["status"],
                    row["notes"]
                )

                sales.append(sale)

            return sales

        finally:
            cursor.close()
            connection.close()

    # Get sales by customer
    def get_by_customer(self, customer_id):

        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            query = """
                SELECT *
                FROM sales
                WHERE customer_id = %s
                ORDER BY sale_id DESC
            """

            cursor.execute(query, (customer_id,))
            rows = cursor.fetchall()

            sales = []

            for row in rows:
                sale = Sale(
                    row["sale_id"],
                    row["customer_id"],
                    row["user_id"],
                    row["sale_date"],
                    row["total_amount"],
                    row["payment_method"],
                    row["status"],
                    row["notes"]
                )

                sales.append(sale)

            return sales

        finally:
            cursor.close()
            connection.close()

    # Get sales by status
    def get_by_status(self, status):

        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            query = """
                SELECT *
                FROM sales
                WHERE status = %s
                ORDER BY sale_id DESC
            """

            cursor.execute(query, (status,))
            rows = cursor.fetchall()

            sales = []

            for row in rows:
                sale = Sale(
                    row["sale_id"],
                    row["customer_id"],
                    row["user_id"],
                    row["sale_date"],
                    row["total_amount"],
                    row["payment_method"],
                    row["status"],
                    row["notes"]
                )

                sales.append(sale)

            return sales

        finally:
            cursor.close()
            connection.close()

    # Create sale with transaction and stock management
    def create_sale(
        self,
        customer_id,
        user_id,
        items,
        payment_method,
        notes=None
    ):

        if not isinstance(items, list) or not items:
            raise ValueError("Sale must contain at least one item.")

        if payment_method not in (
            "CASH", "CARD", "UPI", "BANK_TRANSFER"
        ):
            raise ValueError("Invalid payment method.")

        for item in items:

            if not isinstance(item, dict):
                raise ValueError("Invalid sale item.")

            product_id = item.get("product_id")
            quantity = item.get("quantity")

            if (
                isinstance(product_id, bool)
                or not isinstance(product_id, int)
                or product_id <= 0
            ):
                raise ValueError("Invalid product ID.")

            if (
                isinstance(quantity, bool)
                or not isinstance(quantity, int)
                or quantity <= 0
            ):
                raise ValueError("Invalid product quantity.")

        connection = None
        cursor = None

        try:
            connection = get_connection()
            cursor = connection.cursor(dictionary=True)

            connection.start_transaction()

            # Create sale header
            query = """
                INSERT INTO sales
                (customer_id, user_id, total_amount,
                 payment_method, status, notes)
                VALUES (%s, %s, %s, %s, %s, %s)
            """

            cursor.execute(
                query,
                (
                    customer_id,
                    user_id,
                    Decimal("0.00"),
                    payment_method,
                    "COMPLETED",
                    notes
                )
            )

            sale_id = cursor.lastrowid
            total_amount = Decimal("0.00")

            for item in items:

                product_id = item["product_id"]
                quantity = item["quantity"]

                # Lock product row
                query = """
                    SELECT selling_price, quantity_in_stock, is_active
                    FROM products
                    WHERE product_id = %s
                    FOR UPDATE
                """

                cursor.execute(query, (product_id,))
                product = cursor.fetchone()

                if product is None:
                    raise ValueError(
                        f"Product ID {product_id} does not exist."
                    )

                if not product["is_active"]:
                    raise ValueError(
                        f"Product ID {product_id} is inactive."
                    )

                if product["quantity_in_stock"] < quantity:
                    raise ValueError(
                        f"Insufficient stock for product ID {product_id}."
                    )

                unit_price = Decimal(str(product["selling_price"]))

                if not unit_price.is_finite() or unit_price <= 0:
                    raise ValueError(
                        f"Invalid selling price for product ID {product_id}."
                    )

                subtotal = unit_price * quantity
                total_amount += subtotal

                # Insert sale item
                query = """
                    INSERT INTO sale_items
                    (sale_id, product_id, quantity, unit_price)
                    VALUES (%s, %s, %s, %s)
                """

                cursor.execute(
                    query,
                    (sale_id, product_id, quantity, unit_price)
                )

                # Deduct stock
                query = """
                    UPDATE products
                    SET quantity_in_stock = quantity_in_stock - %s
                    WHERE product_id = %s
                """

                cursor.execute(query, (quantity, product_id))

                # Record stock movement
                query = """
                    INSERT INTO stock_movements
                    (product_id, user_id, movement_type,
                     quantity, reference_id, notes)
                    VALUES (%s, %s, %s, %s, %s, %s)
                """

                cursor.execute(
                    query,
                    (
                        product_id,
                        user_id,
                        "SALE",
                        quantity,
                        sale_id,
                        f"Sale ID: {sale_id}"
                    )
                )

            # Update total sale amount
            query = """
                UPDATE sales
                SET total_amount = %s
                WHERE sale_id = %s
            """

            cursor.execute(query, (total_amount, sale_id))

            connection.commit()

            return sale_id

        except Exception:
            if connection is not None:
                connection.rollback()
            raise

        finally:
            if cursor is not None:
                cursor.close()

            if connection is not None:
                connection.close()
