
from repositories.product_repository import ProductRepository
from repositories.user_repository import UserRepository
from models.product import Product


class ProductService:

    def __init__(self):
        self.product_repository = ProductRepository()
        self.user_repository = UserRepository()

    def authorize_product_access(self, user, allowed_roles):
        if user is None or not hasattr(user, "user_id"):
            raise PermissionError("Authentication required.")

        active_user = self.user_repository.get_by_id(user.user_id)

        if active_user is None or not active_user.is_active:
            raise PermissionError("User account is inactive or invalid.")

        if active_user.role not in allowed_roles:
            raise PermissionError(
                "You do not have permission to perform this product operation."
            )

        return True

    def validate_product(self, product):

        if not product.product_name.strip():
            raise ValueError("Product name cannot be empty.")

        if not product.sku.strip():
            raise ValueError("Product SKU cannot be empty.")

        if product.purchase_price < 0:
            raise ValueError("Purchase price cannot be negative.")

        if product.selling_price < 0:
            raise ValueError("Selling price cannot be negative.")

        if product.quantity_in_stock < 0:
            raise ValueError("Stock quantity cannot be negative.")

        if product.reorder_level < 0:
            raise ValueError("Reorder level cannot be negative.")

        if product.selling_price < product.purchase_price:
            raise ValueError("Selling price cannot be lower than purchase price.")

        return True

    def add_product(self, product, user):

        self.authorize_product_access(user, ("ADMIN", "MANAGER"))
        self.validate_product(product)

        existing_product = self.product_repository.get_by_sku(product.sku)

        if existing_product is not None:
            raise ValueError("A product with this SKU already exists.")

        return self.product_repository.add_product(product)

    def update_product(self, product, user):

        self.authorize_product_access(user, ("ADMIN", "MANAGER"))

        if product.product_id is None:
            raise ValueError("Product ID is required.")

        self.validate_product(product)

        existing_product = self.product_repository.get_by_id(
            product.product_id
        )

        if existing_product is None:
            raise ValueError("Product does not exist.")

        sku_product = self.product_repository.get_by_sku(product.sku)

        if sku_product is not None and sku_product.product_id != product.product_id:
            raise ValueError("This SKU belongs to another product.")

        return self.product_repository.update_product(product)

    def delete_product(self, product_id, user):

        self.authorize_product_access(user, ("ADMIN", "MANAGER"))

        if product_id is None:
            raise ValueError("Product ID is required.")

        existing_product = self.product_repository.get_by_id(product_id)

        if existing_product is None:
            raise ValueError("Product does not exist.")

        return self.product_repository.delete_product(product_id)

    def get_product(self, product_id, user):

        self.authorize_product_access(
            user, ("ADMIN", "MANAGER", "EMPLOYEE")
        )

        if product_id is None:
            raise ValueError("Product ID is required.")

        product = self.product_repository.get_by_id(product_id)

        if product is None:
            raise ValueError("Product does not exist.")

        return product

    def get_all_products(self, user):

        self.authorize_product_access(user, ("ADMIN", "MANAGER"))

        return self.product_repository.get_all()

    def get_low_stock_products(self, user):

        self.authorize_product_access(user, ("ADMIN", "MANAGER"))

        return self.product_repository.get_low_stock_products()

    def get_active_products(self, user):

        self.authorize_product_access(
            user, ("ADMIN", "MANAGER", "EMPLOYEE")
        )

        products = self.product_repository.get_all()

        return [
            product for product in products
            if product.is_product_active()
        ]
