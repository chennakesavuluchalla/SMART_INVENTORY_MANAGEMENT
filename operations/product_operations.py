
from services.product_service import ProductService
from models.product import Product


class ProductOperations:

    def __init__(self):
        self.product_service = ProductService()

    def add_product(self, user):

        print("\n========== ADD NEW PRODUCT ==========")

        try:
            product_name = input("Enter product name: ").strip()
            sku = input("Enter product SKU: ").strip()
            category_id = int(input("Enter category ID: "))

            supplier_input = input(
                "Enter supplier ID (press Enter if none): "
            ).strip()
            supplier_id = int(supplier_input) if supplier_input else None

            description = input("Enter product description: ").strip()

            purchase_price = float(input("Enter purchase price: "))
            selling_price = float(input("Enter selling price: "))

            quantity = int(input("Enter stock quantity: "))
            reorder_level = int(input("Enter reorder level: "))

            product = Product(
                None,
                product_name,
                sku,
                category_id,
                supplier_id,
                description,
                purchase_price,
                selling_price,
                quantity,
                reorder_level,
                1
            )

            product_id = self.product_service.add_product(product, user)

            print("\nProduct added successfully!")
            print("New Product ID:", product_id)

        except (ValueError, PermissionError, RuntimeError) as error:
            print("\nUnable to add product:", error)

        except Exception as error:
            print("\nUnexpected error:", error)

    def view_all_products(self, user):

        print("\n========== ALL PRODUCTS ==========")

        try:
            products = self.product_service.get_all_products(user)

            if not products:
                print("No products found.")
                return

            for product in products:
                print("\n" + product.get_product_details())
                print("----------------------------------")

        except (PermissionError, RuntimeError) as error:
            print("Unable to retrieve products:", error)

    def search_product(self, user):

        print("\n========== SEARCH PRODUCT ==========")

        try:
            product_id = int(input("Enter Product ID: "))

            product = self.product_service.get_product(product_id, user)

            print("\nProduct found successfully!")
            print(product.get_product_details())

        except (ValueError, PermissionError, RuntimeError) as error:
            print("\nUnable to search product:", error)

    def update_product(self, user):

        print("\n========== UPDATE PRODUCT ==========")

        try:
            product_id = int(input("Enter Product ID to update: "))

            product = self.product_service.get_product(product_id, user)

            print("\nCurrent Product Details:")
            print(product.get_product_details())

            print("\nEnter New Product Details:")

            product.product_name = input("Enter product name: ").strip()
            product.sku = input("Enter product SKU: ").strip()
            product.category_id = int(input("Enter category ID: "))

            supplier_input = input(
                "Enter supplier ID (press Enter if none): "
            ).strip()
            product.supplier_id = int(supplier_input) if supplier_input else None

            product.description = input("Enter description: ").strip()
            product.purchase_price = float(input("Enter purchase price: "))
            product.selling_price = float(input("Enter selling price: "))
            product.quantity_in_stock = int(input("Enter stock quantity: "))
            product.reorder_level = int(input("Enter reorder level: "))

            result = self.product_service.update_product(product, user)

            if result:
                print("\nProduct updated successfully!")
            else:
                print("\nNo changes were made.")

        except (ValueError, PermissionError, RuntimeError) as error:
            print("\nUnable to update product:", error)

    def delete_product(self, user):

        print("\n========== DELETE PRODUCT ==========")

        try:
            product_id = int(input("Enter Product ID to delete: "))

            product = self.product_service.get_product(product_id, user)

            print("\nProduct Details:")
            print(product.get_product_details())

            confirmation = input(
                "\nAre you sure you want to deactivate this product? (yes/no): "
            ).strip().lower()

            if confirmation == "yes":

                result = self.product_service.delete_product(product_id, user)

                if result:
                    print("\nProduct deactivated successfully!")
                else:
                    print("\nProduct could not be deactivated.")

            else:
                print("\nProduct deletion cancelled.")

        except (ValueError, PermissionError, RuntimeError) as error:
            print("\nUnable to delete product:", error)

    def view_low_stock_products(self, user):

        print("\n========== LOW STOCK PRODUCTS ==========")

        try:
            products = self.product_service.get_low_stock_products(user)

            if not products:
                print("No low-stock products found.")
                return

            for product in products:
                print("\n" + product.get_product_details())
                print("----------------------------------")

        except (PermissionError, RuntimeError) as error:
            print("Unable to retrieve low-stock products:", error)

    def view_active_products(self, user):

        print("\n========== ACTIVE PRODUCTS ==========")

        try:
            products = self.product_service.get_active_products(user)

            if not products:
                print("No active products found.")
                return

            for product in products:
                print("\n" + product.get_product_details())
                print("----------------------------------")

        except (PermissionError, RuntimeError) as error:
            print("Unable to retrieve active products:", error)
