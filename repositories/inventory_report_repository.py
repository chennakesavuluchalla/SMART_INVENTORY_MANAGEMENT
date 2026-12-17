
from db_connection import get_connection


class InventoryReportRepository:

    def get_current_stock_report(self):
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            query = """
                SELECT
                    p.product_id,
                    p.product_name,
                    p.sku,
                    c.category_name,
                    s.supplier_name,
                    p.quantity_in_stock,
                    p.reorder_level,
                    p.purchase_price,
                    p.selling_price
                FROM products p
                LEFT JOIN categories c
                    ON p.category_id = c.category_id
                LEFT JOIN suppliers s
                    ON p.supplier_id = s.supplier_id
                WHERE p.is_active = 1
                ORDER BY p.product_name
            """

            cursor.execute(query)
            return cursor.fetchall()

        finally:
            cursor.close()
            connection.close()



    
    def get_low_stock_report(self):
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            query = """
                SELECT
                    p.product_id,
                    p.product_name,
                    p.sku,
                    c.category_name,
                    p.quantity_in_stock,
                    p.reorder_level
                FROM products p
                LEFT JOIN categories c
                    ON p.category_id = c.category_id
                WHERE p.is_active = 1
                  AND p.quantity_in_stock > 0
                  AND p.quantity_in_stock <= p.reorder_level
                ORDER BY p.quantity_in_stock ASC
            """

            cursor.execute(query)
            return cursor.fetchall()

        finally:
            cursor.close()
            connection.close()

    
    def get_out_of_stock_report(self):
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            query = """
                SELECT
                    p.product_id,
                    p.product_name,
                    p.sku,
                    c.category_name,
                    p.quantity_in_stock,
                    p.reorder_level
                FROM products p
                LEFT JOIN categories c
                    ON p.category_id = c.category_id
                WHERE p.is_active = 1
                  AND p.quantity_in_stock = 0
                ORDER BY p.product_name
            """

            cursor.execute(query)
            return cursor.fetchall()

        finally:
            cursor.close()
            connection.close()


    
    def get_inventory_valuation_report(self):
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            query = """
                SELECT
                    COUNT(product_id) AS total_products,
                    SUM(quantity_in_stock) AS total_stock_quantity,
                    SUM(quantity_in_stock * purchase_price)
                        AS total_cost_value,
                    SUM(quantity_in_stock * selling_price)
                        AS total_selling_value
                FROM products
                WHERE is_active = 1
            """

            cursor.execute(query)
            return cursor.fetchone()

        finally:
            cursor.close()
            connection.close()


    
    def get_stock_movement_report(self):
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            query = """
                SELECT
                    sm.movement_id,
                    sm.product_id,
                    p.product_name,
                    sm.user_id,
                    u.username,
                    sm.movement_type,
                    sm.quantity,
                    sm.reference_id,
                    sm.notes,
                    sm.movement_date
                FROM stock_movements sm
                INNER JOIN products p
                    ON sm.product_id = p.product_id
                INNER JOIN users u
                    ON sm.user_id = u.user_id
                ORDER BY sm.movement_date DESC,
                         sm.movement_id DESC
            """

            cursor.execute(query)
            return cursor.fetchall()

        finally:
            cursor.close()
            connection.close()


    
    def get_inventory_adjustment_report(self):
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            query = """
                SELECT
                    ia.adjustment_id,
                    ia.product_id,
                    p.product_name,
                    ia.user_id,
                    u.username,
                    ia.adjustment_type,
                    ia.quantity,
                    ia.reason,
                    ia.notes,
                    ia.adjustment_date
                FROM inventory_adjustments ia
                INNER JOIN products p
                    ON ia.product_id = p.product_id
                INNER JOIN users u
                    ON ia.user_id = u.user_id
                ORDER BY ia.adjustment_date DESC,
                         ia.adjustment_id DESC
            """

            cursor.execute(query)
            return cursor.fetchall()

        finally:
            cursor.close()
            connection.close()




