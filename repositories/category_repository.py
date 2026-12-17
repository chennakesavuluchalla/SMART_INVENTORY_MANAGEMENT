
from db_connection import get_connection
from models.category import Category


class CategoryRepository:

    def get_by_id(self, category_id):

        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT *
            FROM categories
            WHERE category_id = %s
        """

        cursor.execute(query, (category_id,))
        result = cursor.fetchone()

        cursor.close()
        connection.close()

        if result is None:
            return None

        return Category(
            result["category_id"],
            result["category_name"],
            result["description"],
            result["is_active"]
        )



    
    def get_all(self):

        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT *
            FROM categories
            ORDER BY category_id
        """

        cursor.execute(query)
        results = cursor.fetchall()

        cursor.close()
        connection.close()

        categories = []

        for result in results:
            category = Category(
                result["category_id"],
                result["category_name"],
                result["description"],
                result["is_active"]
            )

            categories.append(category)

        return categories




    
    def add_category(self, category):

        connection = get_connection()
        cursor = connection.cursor()

        query = """
            INSERT INTO categories (
                category_name,
                description,
                is_active
            )
            VALUES (%s, %s, %s)
        """

        values = (
            category.category_name,
            category.description,
            category.is_active
        )

        cursor.execute(query, values)

        connection.commit()

        category_id = cursor.lastrowid

        cursor.close()
        connection.close()

        return category_id



    
    def update_category(self, category):

        connection = get_connection()
        cursor = connection.cursor()

        query = """
            UPDATE categories
            SET category_name = %s,
                description = %s
            WHERE category_id = %s
        """

        values = (
            category.category_name,
            category.description,
            category.category_id
        )

        cursor.execute(query, values)

        connection.commit()

        rows_affected = cursor.rowcount

        cursor.close()
        connection.close()

        return rows_affected



    
    def delete_category(self, category_id):

        connection = get_connection()
        cursor = connection.cursor()

        query = """
            UPDATE categories
            SET is_active = 0
            WHERE category_id = %s
        """

        cursor.execute(query, (category_id,))

        connection.commit()

        rows_affected = cursor.rowcount

        cursor.close()
        connection.close()

        return rows_affected
    
    # ================= REACTIVATE CATEGORY =================

    def reactivate_category(self, category_id):

        connection = get_connection()
        cursor = connection.cursor()

        try:
            query = """
                UPDATE categories
                SET is_active = 1
                WHERE category_id = %s
            """

            cursor.execute(query, (category_id,))
            connection.commit()

            return cursor.rowcount

        except Exception:
            connection.rollback()
            raise

        finally:
            cursor.close()
            connection.close()





