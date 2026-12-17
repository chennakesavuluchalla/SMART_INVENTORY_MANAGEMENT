
class Product:

    def __init__(
        self,
        product_id,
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
    ):

        self.product_id = product_id
        self.product_name = product_name
        self.sku = sku
        self.category_id = category_id
        self.supplier_id = supplier_id
        self.description = description
        self.purchase_price = purchase_price
        self.selling_price = selling_price
        self.quantity_in_stock = quantity_in_stock
        self.reorder_level = reorder_level
        self.is_active = is_active

    def is_product_active(self):
        return bool(self.is_active)

    def is_low_stock(self):
        return self.quantity_in_stock <= self.reorder_level

    def get_profit_per_unit(self):
        return self.selling_price - self.purchase_price

    def get_product_details(self):
        return (
            f"Product ID: {self.product_id}\n"
            f"Product Name: {self.product_name}\n"
            f"SKU: {self.sku}\n"
            f"Category ID: {self.category_id}\n"
            f"Supplier ID: {self.supplier_id}\n"
            f"Purchase Price: {self.purchase_price}\n"
            f"Selling Price: {self.selling_price}\n"
            f"Stock Quantity: {self.quantity_in_stock}\n"
            f"Reorder Level: {self.reorder_level}\n"
            f"Active: {self.is_product_active()}"
        )
