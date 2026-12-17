
from db_connection import get_connection


class PurchaseReportRepository:

    def get_daily_purchase_summary(self, report_date):

        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            query = """
                SELECT
                    %s AS purchase_date,

                    COUNT(purchase_id) AS total_purchases,

                    COALESCE(SUM(total_amount), 0)
                        AS total_purchase_amount

                FROM purchases

                WHERE DATE(purchase_date) = %s
                  AND status = 'COMPLETED'
                  AND EXISTS (
                      SELECT 1
                      FROM purchase_items pi
                      WHERE pi.purchase_id = purchases.purchase_id
                  )
            """

            cursor.execute(
                query,
                (report_date, report_date)
            )

            return cursor.fetchone()

        finally:
            cursor.close()
            connection.close()



    
    def get_monthly_purchase_summary(self, year, month):

        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            query = """
                SELECT
                    %s AS report_year,
                    %s AS report_month,

                    COUNT(purchase_id) AS total_purchases,

                    COALESCE(SUM(total_amount), 0)
                        AS total_purchase_amount

                FROM purchases

                WHERE YEAR(purchase_date) = %s
                  AND MONTH(purchase_date) = %s
                  AND status = 'COMPLETED'
                  AND EXISTS (
                      SELECT 1
                      FROM purchase_items pi
                      WHERE pi.purchase_id = purchases.purchase_id
                  )
               
            """

            cursor.execute(
                query,
                (year, month, year, month)
            )

            return cursor.fetchone()

        finally:
            cursor.close()
            connection.close()



    def get_yearly_purchase_summary(self, year):
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            query = """
                SELECT
                    %s AS report_year,
                    COUNT(purchase_id) AS total_purchases,
                    COALESCE(
                        SUM(total_amount), 0
                    ) AS total_purchase_amount
                FROM purchases
                WHERE YEAR(purchase_date) = %s
                  AND status = 'COMPLETED'
                  AND EXISTS (
                      SELECT 1
                      FROM purchase_items pi
                      WHERE pi.purchase_id = purchases.purchase_id
                  )
            """

            cursor.execute(query, (year, year))

            return cursor.fetchone()

        finally:
            cursor.close()
            connection.close()


    def get_product_wise_purchase_report(self):
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            query = """
                SELECT
                    p.product_id,
                    p.product_name,
                    SUM(pi.quantity) AS total_quantity_purchased,
                    SUM(pi.subtotal) AS total_purchase_amount,
                    AVG(pi.unit_cost) AS average_purchase_cost
                FROM purchase_items pi
                JOIN purchases pu
                    ON pi.purchase_id = pu.purchase_id
                JOIN products p
                    ON pi.product_id = p.product_id
                WHERE pu.status = 'COMPLETED'
                GROUP BY
                    p.product_id,
                    p.product_name
                ORDER BY total_purchase_amount DESC
            """

            cursor.execute(query)

            return cursor.fetchall()

        finally:
            cursor.close()
            connection.close()



    def get_supplier_wise_purchase_report(self):
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            query = """
                SELECT
                    s.supplier_id,
                    s.supplier_name,
                    COUNT(DISTINCT pu.purchase_id) AS total_purchases,
                    COALESCE(SUM(pi.quantity), 0) AS total_quantity_purchased,
                    COALESCE(SUM(pi.subtotal), 0) AS total_purchase_amount
                FROM purchases pu
                JOIN suppliers s
                    ON pu.supplier_id = s.supplier_id
                JOIN purchase_items pi
                    ON pu.purchase_id = pi.purchase_id
                WHERE pu.status = 'COMPLETED'
                GROUP BY
                    s.supplier_id,
                    s.supplier_name
                ORDER BY total_purchase_amount DESC
            """

            cursor.execute(query)

            return cursor.fetchall()

        finally:
            cursor.close()
            connection.close()




    def get_purchase_status_summary(self):
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            query = """
                SELECT
                    status,
                    COUNT(purchase_id) AS total_purchases,
                    COALESCE(
                        SUM(total_amount), 0
                    ) AS total_purchase_amount
                FROM purchases
                GROUP BY status
                ORDER BY status
            """

            cursor.execute(query)

            return cursor.fetchall()

        finally:
            cursor.close()
            connection.close()
