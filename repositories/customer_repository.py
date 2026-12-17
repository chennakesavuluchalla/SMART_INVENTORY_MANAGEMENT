from db_connection import get_connection
from models.customer import Customer


class CustomerRepository:

    def __init__(self):
        pass


    def get_by_id(self, customer_id):
        connection = get_connection()
        cursor = connection.cursor()

        try:
            query = """
                SELECT *
                FROM customers
                WHERE customer_id = %s
            """

            cursor.execute(query, (customer_id,))
            row = cursor.fetchone()

            if row is None:
                return None

            return Customer(*row)

        finally:
            cursor.close()
            connection.close()


    def get_all(self):
        connection = get_connection()
        cursor = connection.cursor()

        try:
            query = """
                SELECT *
                FROM customers
                ORDER BY customer_id DESC
            """

            cursor.execute(query)
            rows = cursor.fetchall()

            customers = []

            for row in rows:
                customers.append(Customer(*row))

            return customers

        finally:
            cursor.close()
            connection.close()


    def get_active_customers(self):
        connection = get_connection()
        cursor = connection.cursor()

        try:
            query = """
                SELECT *
                FROM customers
                WHERE is_active = 1
                ORDER BY customer_name
            """

            cursor.execute(query)
            rows = cursor.fetchall()

            customers = []

            for row in rows:
                customers.append(Customer(*row))

            return customers

        finally:
            cursor.close()
            connection.close()


    def add_customer(self, customer):
        connection = get_connection()
        cursor = connection.cursor()

        try:
            query = """
                INSERT INTO customers
                (customer_name, phone, email, address)
                VALUES (%s, %s, %s, %s)
            """

            values = (
                customer.customer_name,
                customer.phone,
                customer.email,
                customer.address
            )

            cursor.execute(query, values)
            connection.commit()

            return cursor.lastrowid

        except Exception:
            connection.rollback()
            raise

        finally:
            cursor.close()
            connection.close()


    def update_customer(self, customer):
        connection = get_connection()
        cursor = connection.cursor()

        try:
            query = """
                UPDATE customers
                SET customer_name = %s,
                    phone = %s,
                    email = %s,
                    address = %s
                WHERE customer_id = %s
            """

            values = (
                customer.customer_name,
                customer.phone,
                customer.email,
                customer.address,
                customer.customer_id
            )

            cursor.execute(query, values)
            connection.commit()

            return cursor.rowcount > 0

        except Exception:
            connection.rollback()
            raise

        finally:
            cursor.close()
            connection.close()



    def deactivate_customer(self, customer_id):
        connection = get_connection()
        cursor = connection.cursor()

        try:
            query = """
                UPDATE customers
                SET is_active = 0
                WHERE customer_id = %s
            """

            cursor.execute(query, (customer_id,))
            connection.commit()

            return cursor.rowcount > 0

        except Exception:
            connection.rollback()
            raise

        finally:
            cursor.close()
            connection.close()
