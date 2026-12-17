
from db_connection import get_connection


class DashboardRepository:

    def __init__(self):
        pass

    def get_total_active_products(self):

        connection = None
        cursor = None

        try:
            connection = get_connection()

            if connection is None:
                return 0

            cursor = connection.cursor(dictionary=True)

            query = """
                SELECT COUNT(*) AS total_products
                FROM products
                WHERE is_active = 1
            """

            cursor.execute(query)
            result = cursor.fetchone()

            return result["total_products"]

        except Exception as e:
            print("Error fetching total active products:", e)
            return 0

        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()

    def get_total_inventory_quantity(self):

        connection = None
        cursor = None

        try:
            connection = get_connection()

            if connection is None:
                return 0

            cursor = connection.cursor(dictionary=True)

            query = """
                SELECT COALESCE(SUM(quantity_in_stock), 0)
                AS total_quantity
                FROM products
                WHERE is_active = 1
            """

            cursor.execute(query)
            result = cursor.fetchone()

            return result["total_quantity"]

        except Exception as e:
            print("Error fetching total inventory quantity:", e)
            return 0

        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()

    def get_total_inventory_cost_value(self):

        connection = None
        cursor = None

        try:
            connection = get_connection()

            if connection is None:
                return 0

            cursor = connection.cursor(dictionary=True)

            query = """
                SELECT COALESCE(
                    SUM(quantity_in_stock * purchase_price), 0
                ) AS total_cost_value
                FROM products
                WHERE is_active = 1
            """

            cursor.execute(query)
            result = cursor.fetchone()

            return result["total_cost_value"]

        except Exception as e:
            print("Error fetching inventory cost value:", e)
            return 0

        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()

    def get_total_inventory_selling_value(self):

        connection = None
        cursor = None

        try:
            connection = get_connection()

            if connection is None:
                return 0

            cursor = connection.cursor(dictionary=True)

            query = """
                SELECT COALESCE(
                    SUM(quantity_in_stock * selling_price), 0
                ) AS total_selling_value
                FROM products
                WHERE is_active = 1
            """

            cursor.execute(query)
            result = cursor.fetchone()

            return result["total_selling_value"]

        except Exception as e:
            print("Error fetching inventory selling value:", e)
            return 0

        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()

    def get_today_sales_summary(self):

        connection = None
        cursor = None

        try:
            connection = get_connection()

            if connection is None:
                return {
                    "total_sales": 0,
                    "total_revenue": 0
                }

            cursor = connection.cursor(dictionary=True)

            query = """
                SELECT
                    COUNT(*) AS total_sales,
                    COALESCE(SUM(total_amount), 0) AS total_revenue
                FROM sales
                WHERE DATE(sale_date) = CURDATE()
                AND status = 'COMPLETED'
            """

            cursor.execute(query)
            return cursor.fetchone()

        except Exception as e:
            print("Error fetching today's sales summary:", e)
            return {
                "total_sales": 0,
                "total_revenue": 0
            }

        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()

    def get_total_purchases_summary(self):

        connection = None
        cursor = None

        try:
            connection = get_connection()

            if connection is None:
                return {
                    "total_purchases": 0,
                    "total_amount": 0
                }

            cursor = connection.cursor(dictionary=True)

            query = """
                SELECT
                    COUNT(*) AS total_purchases,
                    COALESCE(SUM(total_amount), 0) AS total_amount
                FROM purchases
                WHERE status = 'COMPLETED'
            """

            cursor.execute(query)
            return cursor.fetchone()

        except Exception as e:
            print("Error fetching total purchases summary:", e)
            return {
                "total_purchases": 0,
                "total_amount": 0
            }

        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()

    def get_low_stock_alerts(self):

        connection = None
        cursor = None

        try:
            connection = get_connection()

            if connection is None:
                return []

            cursor = connection.cursor(dictionary=True)

            query = """
                SELECT
                    product_id,
                    product_name,
                    sku,
                    quantity_in_stock,
                    reorder_level
                FROM products
                WHERE is_active = 1
                AND quantity_in_stock <= reorder_level
                ORDER BY quantity_in_stock ASC
            """

            cursor.execute(query)
            return cursor.fetchall()

        except Exception as e:
            print("Error fetching low-stock alerts:", e)
            return []

        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()

    def get_top_selling_products(self):

        connection = None
        cursor = None

        try:
            connection = get_connection()

            if connection is None:
                return []

            cursor = connection.cursor(dictionary=True)

            query = """
                SELECT
                    p.product_id,
                    p.product_name,
                    p.sku,
                    SUM(si.quantity) AS total_quantity_sold,
                    SUM(si.subtotal) AS total_sales_amount
                FROM sale_items si
                JOIN sales s
                    ON si.sale_id = s.sale_id
                JOIN products p
                    ON si.product_id = p.product_id
                WHERE s.status IN ('COMPLETED', 'REFUNDED')
                GROUP BY
                    p.product_id,
                    p.product_name,
                    p.sku
                ORDER BY total_quantity_sold DESC
                LIMIT 5
            """

            cursor.execute(query)
            return cursor.fetchall()

        except Exception as e:
            print("Error fetching top-selling products:", e)
            return []

        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()

    def get_recent_transactions(self):

        connection = None
        cursor = None

        try:
            connection = get_connection()

            if connection is None:
                return []

            cursor = connection.cursor(dictionary=True)

            query = """
                SELECT *
                FROM (
                    SELECT
                        'SALE' AS transaction_type,
                        sale_id AS transaction_id,
                        sale_date AS transaction_date,
                        total_amount AS amount,
                        status
                    FROM sales

                    UNION ALL

                    SELECT
                        'PURCHASE' AS transaction_type,
                        purchase_id AS transaction_id,
                        purchase_date AS transaction_date,
                        total_amount AS amount,
                        status
                    FROM purchases
                ) AS transactions

                ORDER BY transaction_date DESC
                LIMIT 10
            """

            cursor.execute(query)
            return cursor.fetchall()

        except Exception as e:
            print("Error fetching recent transactions:", e)
            return []

        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()
