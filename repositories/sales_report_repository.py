from db_connection import get_connection


class SalesReportRepository:

 
    def get_daily_sales_summary(self, report_date):

        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            query = """
                SELECT
                    %s AS sale_date,

                    (
                        SELECT COUNT(*)
                        FROM sales
                        WHERE DATE(sale_date) = %s
                          AND status IN ('COMPLETED', 'REFUNDED')
                    ) AS total_sales,

                    (
                        SELECT COALESCE(SUM(total_amount), 0)
                        FROM sales
                        WHERE DATE(sale_date) = %s
                          AND status IN ('COMPLETED', 'REFUNDED')
                    ) AS gross_sales,

                    (
                        SELECT COALESCE(SUM(total_refund), 0)
                        FROM sales_returns
                        WHERE DATE(return_date) = %s
                          AND status = 'COMPLETED'
                    ) AS total_refunds
            """

            cursor.execute(
                query,
                (
                    report_date,
                    report_date,
                    report_date,
                    report_date
                )
            )

            result = cursor.fetchone()

            result["net_sales"] = (
                result["gross_sales"] - result["total_refunds"]
            )

            return result

        finally:
            cursor.close()
            connection.close()



    def get_monthly_sales_summary(self, year, month):

        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            query = """
                SELECT
                    %s AS report_year,
                    %s AS report_month,

                    (
                        SELECT COUNT(*)
                        FROM sales
                        WHERE YEAR(sale_date) = %s
                          AND MONTH(sale_date) = %s
                          AND status IN ('COMPLETED', 'REFUNDED')
                    ) AS total_sales,

                    (
                        SELECT COALESCE(SUM(total_amount), 0)
                        FROM sales
                        WHERE YEAR(sale_date) = %s
                          AND MONTH(sale_date) = %s
                          AND status IN ('COMPLETED', 'REFUNDED')
                    ) AS gross_sales,

                    (
                        SELECT COALESCE(SUM(total_refund), 0)
                        FROM sales_returns
                        WHERE YEAR(return_date) = %s
                          AND MONTH(return_date) = %s
                          AND status = 'COMPLETED'
                    ) AS total_refunds
            """

            cursor.execute(
                query,
                (
                    year, month,
                    year, month,
                    year, month,
                    year, month
                )
            )

            result = cursor.fetchone()

            result["net_sales"] = (
                result["gross_sales"] - result["total_refunds"]
            )

            return result

        finally:
            cursor.close()
            connection.close()
    



    


    def get_yearly_sales_summary(self, year):

        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            query = """
                SELECT
                    %s AS report_year,

                    (
                        SELECT COUNT(*)
                        FROM sales
                        WHERE YEAR(sale_date) = %s
                          AND status IN ('COMPLETED', 'REFUNDED')
                    ) AS total_sales,

                    (
                        SELECT COALESCE(SUM(total_amount), 0)
                        FROM sales
                        WHERE YEAR(sale_date) = %s
                          AND status IN ('COMPLETED', 'REFUNDED')
                    ) AS gross_sales,

                    (
                        SELECT COALESCE(SUM(total_refund), 0)
                        FROM sales_returns
                        WHERE YEAR(return_date) = %s
                          AND status = 'COMPLETED'
                    ) AS total_refunds
            """

            cursor.execute(
                query,
                (year, year, year, year)
            )

            result = cursor.fetchone()

            result["net_sales"] = (
                result["gross_sales"] - result["total_refunds"]
            )

            return result

        finally:
            cursor.close()
            connection.close()
    

    
    def get_product_wise_sales_report(self):

        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            query = """
                SELECT
                    p.product_id,
                    p.product_name,

                    SUM(si.quantity) AS gross_quantity_sold,

                    SUM(
                        COALESCE(r.returned_quantity, 0)
                    ) AS total_quantity_returned,

                    SUM(si.quantity) -
                    SUM(
                        COALESCE(r.returned_quantity, 0)
                    ) AS total_quantity_sold,

                    SUM(si.subtotal) AS gross_revenue,

                    SUM(
                        COALESCE(r.refunded_amount, 0)
                    ) AS total_refunded,

                    SUM(si.subtotal) -
                    SUM(
                        COALESCE(r.refunded_amount, 0)
                    ) AS total_revenue

                FROM sale_items si

                INNER JOIN sales s
                    ON si.sale_id = s.sale_id

                INNER JOIN products p
                    ON si.product_id = p.product_id

                LEFT JOIN (
                    SELECT
                        sri.sale_item_id,
                        SUM(sri.quantity) AS returned_quantity,
                        SUM(sri.subtotal) AS refunded_amount

                    FROM sales_return_items sri

                    INNER JOIN sales_returns sr
                        ON sri.return_id = sr.return_id

                    WHERE sr.status = 'COMPLETED'

                    GROUP BY sri.sale_item_id

                ) r
                    ON si.sale_item_id = r.sale_item_id

                WHERE s.status IN ('COMPLETED', 'REFUNDED')

                GROUP BY
                    p.product_id,
                    p.product_name

                ORDER BY total_revenue DESC
            """

            cursor.execute(query)
            return cursor.fetchall()

        finally:
            cursor.close()
            connection.close()

    
    def get_payment_method_report(self):

        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            query = """
                SELECT
                    s.payment_method,

                    COUNT(s.sale_id) AS total_sales,

                    COALESCE(SUM(s.total_amount), 0)
                        AS gross_revenue,

                    COALESCE(SUM(r.total_refunded), 0)
                        AS total_refunded,

                    COALESCE(SUM(s.total_amount), 0) -
                    COALESCE(SUM(r.total_refunded), 0)
                        AS total_revenue

                FROM sales s

                LEFT JOIN (
                    SELECT
                        sale_id,
                        SUM(total_refund) AS total_refunded

                    FROM sales_returns

                    WHERE status = 'COMPLETED'

                    GROUP BY sale_id

                ) r
                    ON s.sale_id = r.sale_id

                WHERE s.status IN ('COMPLETED', 'REFUNDED')

                GROUP BY s.payment_method

                ORDER BY total_revenue DESC
            """

            cursor.execute(query)
            return cursor.fetchall()

        finally:
            cursor.close()
            connection.close()




    def get_sales_return_summary(self):

        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            query = """
                SELECT
                    (
                        SELECT COUNT(*)
                        FROM sales_returns
                        WHERE status = 'COMPLETED'
                    ) AS total_returns,

                    (
                        SELECT COALESCE(SUM(total_refund), 0)
                        FROM sales_returns
                        WHERE status = 'COMPLETED'
                    ) AS total_refund_amount,

                    (
                        SELECT COALESCE(SUM(sri.quantity), 0)
                        FROM sales_return_items sri
                        INNER JOIN sales_returns sr
                            ON sri.return_id = sr.return_id
                        WHERE sr.status = 'COMPLETED'
                    ) AS total_quantity_returned
            """

            cursor.execute(query)
            return cursor.fetchone()

        finally:
            cursor.close()
            connection.close()



    def get_net_sales_summary(self):

        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            query = """
                SELECT
                    (
                        SELECT COALESCE(SUM(total_amount), 0)
                        FROM sales
                        WHERE status IN ('COMPLETED', 'REFUNDED')
                    ) AS gross_sales,

                    (
                        SELECT COALESCE(SUM(total_refund), 0)
                        FROM sales_returns
                        WHERE status = 'COMPLETED'
                    ) AS total_refunds,

                    (
                        SELECT COALESCE(SUM(total_amount), 0)
                        FROM sales
                        WHERE status IN ('COMPLETED', 'REFUNDED')
                    )
                    -
                    (
                        SELECT COALESCE(SUM(total_refund), 0)
                        FROM sales_returns
                        WHERE status = 'COMPLETED'
                    ) AS net_sales
            """

            cursor.execute(query)
            return cursor.fetchone()

        finally:
            cursor.close()
            connection.close()



