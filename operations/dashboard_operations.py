
from services.dashboard_service import DashboardService


class DashboardOperations:

    def __init__(self):
        self.dashboard_service = DashboardService()

    def display_total_active_products(self, user):
        total_products = self.dashboard_service.get_total_active_products(user)
        print("\nTotal Active Products:", total_products)

    def display_total_inventory_quantity(self, user):
        total_quantity = self.dashboard_service.get_total_inventory_quantity(user)
        print("\nTotal Inventory Quantity:", total_quantity)

    def display_total_inventory_cost_value(self, user):
        cost_value = self.dashboard_service.get_total_inventory_cost_value(user)
        print("\nTotal Inventory Cost Value: ₹", cost_value)

    def display_total_inventory_selling_value(self, user):
        selling_value = self.dashboard_service.get_total_inventory_selling_value(user)
        print("\nTotal Inventory Selling Value: ₹", selling_value)

    def display_today_sales_summary(self, user):
        today_sales = self.dashboard_service.get_today_sales_summary(user)

        print("\nToday's Sales Summary:")
        print("Total Sales:", today_sales["total_sales"])
        print("Total Revenue: ₹", today_sales["total_revenue"])

    def display_total_purchases_summary(self, user):
        purchase_summary = self.dashboard_service.get_total_purchases_summary(user)

        print("\nTotal Purchases Summary:")
        print("Total Completed Purchases:", purchase_summary["total_purchases"])
        print("Total Purchase Amount: ₹", purchase_summary["total_amount"])

    def display_low_stock_alerts(self, user):
        low_stock = self.dashboard_service.get_low_stock_alerts(user)

        print("\nLow Stock Alerts:")

        if low_stock:
            for product in low_stock:
                print("\nProduct:", product["product_name"])
                print("SKU:", product["sku"])
                print("Current Stock:", product["quantity_in_stock"])
                print("Reorder Level:", product["reorder_level"])
        else:
            print("No low-stock products found.")

    def display_top_selling_products(self, user):
        top_products = self.dashboard_service.get_top_selling_products(user)

        print("\nTop-Selling Products:")

        if top_products:
            for product in top_products:
                print("\nProduct:", product["product_name"])
                print("SKU:", product["sku"])
                print("Quantity Sold:", product["total_quantity_sold"])
                print("Sales Amount: ₹", product["total_sales_amount"])
        else:
            print("No sales records found.")

    def display_recent_transactions(self, user):
        transactions = self.dashboard_service.get_recent_transactions(user)

        print("\nRecent Transactions:")

        if transactions:
            for transaction in transactions:
                print("\nTransaction Type:", transaction["transaction_type"])
                print("Transaction ID:", transaction["transaction_id"])
                print("Date:", transaction["transaction_date"])
                print("Amount: ₹", transaction["amount"])
                print("Status:", transaction["status"])
        else:
            print("No transactions found.")

    def dashboard_menu(self, user):

        while True:
            print("\n========== BUSINESS DASHBOARD ==========")
            print("1. Total Active Products")
            print("2. Total Inventory Quantity")
            print("3. Inventory Cost Value")
            print("4. Inventory Selling Value")
            print("5. Today's Sales Summary")
            print("6. Total Purchases Summary")
            print("7. Low Stock Alerts")
            print("8. Top-Selling Products")
            print("9. Recent Transactions")
            print("0. Back to Main Menu")

            choice = input("\nEnter your choice: ")

            if choice == "1":
                self.display_total_active_products(user)
            elif choice == "2":
                self.display_total_inventory_quantity(user)
            elif choice == "3":
                self.display_total_inventory_cost_value(user)
            elif choice == "4":
                self.display_total_inventory_selling_value(user)
            elif choice == "5":
                self.display_today_sales_summary(user)
            elif choice == "6":
                self.display_total_purchases_summary(user)
            elif choice == "7":
                self.display_low_stock_alerts(user)
            elif choice == "8":
                self.display_top_selling_products(user)
            elif choice == "9":
                self.display_recent_transactions(user)
            elif choice == "0":
                print("\nReturning to Main Menu...")
                break
            else:
                print("\nInvalid choice. Please try again.")
