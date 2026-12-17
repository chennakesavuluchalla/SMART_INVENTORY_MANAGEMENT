from db_connection import get_connection
from models.product import Product


class ProductRepository:

    def __init__(self):
        pass

    def get_by_id(self, product_id):

        connection = get_connection()

        cursor = connection.cursor(dictionary=True)

        query = "SELECT * FROM products WHERE product_id = %s"

        cursor.execute(query, (product_id,))

        product_data = cursor.fetchone()

        cursor.close()
        connection.close()

        if product_data is None:
            return None

        return Product(
            product_id=product_data["product_id"],
            product_name=product_data["product_name"],
            sku=product_data["sku"],
            category_id=product_data["category_id"],
            supplier_id=product_data["supplier_id"],
            description=product_data["description"],
            purchase_price=product_data["purchase_price"],
            selling_price=product_data["selling_price"],
            quantity_in_stock=product_data["quantity_in_stock"],
            reorder_level=product_data["reorder_level"],
            is_active=product_data["is_active"]
        )

    

    def get_by_sku(self, sku):

        connection = get_connection()

        cursor = connection.cursor(dictionary=True)

        query = "SELECT * FROM products WHERE sku = %s"

        cursor.execute(query, (sku,))

        product_data = cursor.fetchone()

        cursor.close()
        connection.close()

        if product_data is None:
            return None

        return Product(
            product_id=product_data["product_id"],
            product_name=product_data["product_name"],
            sku=product_data["sku"],
            category_id=product_data["category_id"],
            supplier_id=product_data["supplier_id"],
            description=product_data["description"],
            purchase_price=product_data["purchase_price"],
            selling_price=product_data["selling_price"],
            quantity_in_stock=product_data["quantity_in_stock"],
            reorder_level=product_data["reorder_level"],
            is_active=product_data["is_active"]
        )



    def get_all(self):

        connection = get_connection()

        cursor = connection.cursor(dictionary=True)

        query = "SELECT * FROM products"

        cursor.execute(query)

        products_data = cursor.fetchall()

        cursor.close()
        connection.close()

        products = []

        for product_data in products_data:

            product = Product(
                product_id=product_data["product_id"],
                product_name=product_data["product_name"],
                sku=product_data["sku"],
                category_id=product_data["category_id"],
                supplier_id=product_data["supplier_id"],
                description=product_data["description"],
                purchase_price=product_data["purchase_price"],
                selling_price=product_data["selling_price"],
                quantity_in_stock=product_data["quantity_in_stock"],
                reorder_level=product_data["reorder_level"],
                is_active=product_data["is_active"]
            )

            products.append(product)

        return products

    

    def add_product(self, product):

        connection = get_connection()

        cursor = connection.cursor()

        query = """
            INSERT INTO products (
                product_name,
                sku,
                category_id,
                supplier_id,
                description,
                purchase_price,
                selling_price,
                quantity_in_stock,
                reorder_level,
                is_active
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

        values = (
            product.product_name,
            product.sku,
            product.category_id,
            product.supplier_id,
            product.description,
            product.purchase_price,
            product.selling_price,
            product.quantity_in_stock,
            product.reorder_level,
            product.is_active
        )

        cursor.execute(query, values)

        connection.commit()

        new_product_id = cursor.lastrowid

        cursor.close()
        connection.close()

        return new_product_id



    
    
    def update_product(self, product):

        connection = get_connection()
        cursor = connection.cursor()

        try:
            query = """
                UPDATE products
                SET
                    product_name = %s,
                    sku = %s,
                    category_id = %s,
                    supplier_id = %s,
                    description = %s,
                    purchase_price = %s,
                    selling_price = %s,
                    quantity_in_stock = %s,
                    reorder_level = %s,
                    is_active = %s
                WHERE product_id = %s
            """

            values = (
                product.product_name,
                product.sku,
                product.category_id,
                product.supplier_id,
                product.description,
                product.purchase_price,
                product.selling_price,
                product.quantity_in_stock,
                product.reorder_level,
                product.is_active,
                product.product_id
            )

            cursor.execute(query, values)
            connection.commit()

            return cursor.rowcount

        except Exception:
            connection.rollback()
            raise

        finally:
            cursor.close()
            connection.close()

      
      
      
    def delete_product(self, product_id):

        connection = get_connection()

        cursor = connection.cursor()

        query = """
            UPDATE products
            SET is_active = 0
            WHERE product_id = %s
        """

        cursor.execute(query, (product_id,))

        connection.commit()

        rows_affected = cursor.rowcount

        cursor.close()
        connection.close()

        return rows_affected




    def get_low_stock_products(self):

        connection = get_connection()

        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT *
            FROM products
            WHERE quantity_in_stock <= reorder_level
            AND is_active = 1
        """

        cursor.execute(query)

        products_data = cursor.fetchall()

        cursor.close()
        connection.close()

        products = []

        for product_data in products_data:

            product = Product(
                product_id=product_data["product_id"],
                product_name=product_data["product_name"],
                sku=product_data["sku"],
                category_id=product_data["category_id"],
                supplier_id=product_data["supplier_id"],
                description=product_data["description"],
                purchase_price=product_data["purchase_price"],
                selling_price=product_data["selling_price"],
                quantity_in_stock=product_data["quantity_in_stock"],
                reorder_level=product_data["reorder_level"],
                is_active=product_data["is_active"]
            )

            products.append(product)

        return products


    
    def get_selling_price(self, product_id):

        connection = get_connection()
        cursor = connection.cursor()

        try:

            query = """
                SELECT selling_price
                FROM products
                WHERE product_id = %s
                AND is_active = 1
            """

            cursor.execute(query, (product_id,))
            result = cursor.fetchone()

            if result is None:
                return None

            return result[0]

        finally:
            cursor.close()
            connection.close()




   
