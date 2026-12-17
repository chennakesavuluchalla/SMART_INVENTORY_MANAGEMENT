from db_connection import get_connection
from models.supplier import Supplier


class SupplierRepository:

    def __init__(self):
        pass

    def get_by_id(self, supplier_id):

        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT *
            FROM suppliers
            WHERE supplier_id = %s
        """

        cursor.execute(query, (supplier_id,))

        row = cursor.fetchone()

        cursor.close()
        connection.close()

        if row is None:
            return None

        supplier = Supplier(
            supplier_id=row["supplier_id"],
            supplier_name=row["supplier_name"],
            contact_person=row["contact_person"],
            phone=row["phone"],
            email=row["email"],
            address=row["address"],
            is_active=row["is_active"]
        )

        return supplier


    def get_all(self):

        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT *
            FROM suppliers
            ORDER BY supplier_id
        """

        cursor.execute(query)

        rows = cursor.fetchall()

        cursor.close()
        connection.close()

        suppliers = []

        for row in rows:

            supplier = Supplier(
                supplier_id=row["supplier_id"],
                supplier_name=row["supplier_name"],
                contact_person=row["contact_person"],
                phone=row["phone"],
                email=row["email"],
                address=row["address"],
                is_active=row["is_active"]
            )

            suppliers.append(supplier)

        return suppliers




    def add_supplier(self, supplier):

        connection = get_connection()
        cursor = connection.cursor()

        query = """
            INSERT INTO suppliers (
                supplier_name,
                contact_person,
                phone,
                email,
                address,
                is_active
            )
            VALUES (%s, %s, %s, %s, %s, %s)
        """

        values = (
            supplier.supplier_name,
            supplier.contact_person,
            supplier.phone,
            supplier.email,
            supplier.address,
            supplier.is_active
        )

        cursor.execute(query, values)

        connection.commit()

        supplier_id = cursor.lastrowid

        cursor.close()
        connection.close()

        return supplier_id




    def update_supplier(self, supplier):

        connection = get_connection()
        cursor = connection.cursor()

        query = """
            UPDATE suppliers
            SET
                supplier_name = %s,
                contact_person = %s,
                phone = %s,
                email = %s,
                address = %s
            WHERE supplier_id = %s
        """

        values = (
            supplier.supplier_name,
            supplier.contact_person,
            supplier.phone,
            supplier.email,
            supplier.address,
            supplier.supplier_id
        )

        cursor.execute(query, values)

        connection.commit()

        affected_rows = cursor.rowcount

        cursor.close()
        connection.close()

        return affected_rows



    def delete_supplier(self, supplier_id):

        connection = get_connection()
        cursor = connection.cursor()

        query = """
            UPDATE suppliers
            SET is_active = 0
            WHERE supplier_id = %s
        """

        cursor.execute(query, (supplier_id,))

        connection.commit()

        affected_rows = cursor.rowcount

        cursor.close()
        connection.close()

        return affected_rows
