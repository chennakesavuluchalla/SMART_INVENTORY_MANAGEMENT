
from db_connection import get_connection


class InvoiceRepository:

    def __init__(self):
        pass

    def get_invoice_data(self, sale_id):

        if (
            isinstance(sale_id, bool)
            or not isinstance(sale_id, int)
            or sale_id <= 0
        ):
            raise ValueError("Invalid Sale ID.")

        connection = None
        cursor = None

        try:
            connection = get_connection()
            cursor = connection.cursor(dictionary=True)

            # Retrieve sale and customer information
            query = """
                SELECT
                    s.sale_id,
                    s.customer_id,
                    s.user_id,
                    s.sale_date,
                    s.total_amount,
                    s.payment_method,
                    s.status,
                    s.notes,
                    c.customer_name,
                    c.phone AS customer_phone,
                    c.email AS customer_email,
                    c.address AS customer_address,
                    u.full_name AS employee_name
                FROM sales s
                LEFT JOIN customers c
                    ON s.customer_id = c.customer_id
                INNER JOIN users u
                    ON s.user_id = u.user_id
                WHERE s.sale_id = %s
            """

            cursor.execute(query, (sale_id,))
            sale = cursor.fetchone()

            if sale is None:
                return None

            # Retrieve purchased product details
            query = """
                SELECT
                    si.sale_item_id,
                    si.product_id,
                    p.product_name,
                    si.quantity,
                    si.unit_price,
                    si.subtotal
                FROM sale_items si
                INNER JOIN products p
                    ON si.product_id = p.product_id
                WHERE si.sale_id = %s
                ORDER BY si.sale_item_id
            """

            cursor.execute(query, (sale_id,))
            items = cursor.fetchall()

            return {
                "sale": sale,
                "items": items
            }

        finally:
            if cursor is not None:
                cursor.close()

            if connection is not None:
                connection.close()
