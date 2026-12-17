
from services.inventory_report_service import InventoryReportService


class InventoryReportOperations:

    def __init__(self):
        self.inventory_report_service = InventoryReportService()

    def current_stock_report(self):
        try:
            products = self.inventory_report_service.get_current_stock_report()

            print("\n========== CURRENT STOCK REPORT ==========")

            if not products:
                print("\nNo active products found.")
                return

            for product in products:
                print("\n----------------------------------------")
                print(f"Product ID: {product['product_id']}")
                print(f"Product Name: {product['product_name']}")
                print(f"SKU: {product['sku']}")
                print(f"Category: {product['category_name']}")
                print(f"Supplier: {product['supplier_name']}")
                print(f"Quantity in Stock: {product['quantity_in_stock']}")
                print(f"Reorder Level: {product['reorder_level']}")
                print(f"Purchase Price: Rs. {product['purchase_price']}")
                print(f"Selling Price: Rs. {product['selling_price']}")

            print("\n==========================================")

        except Exception as e:
            print(f"\nError displaying current stock report: {e}")


    
    def low_stock_report(self):
        try:
            products = self.inventory_report_service.get_low_stock_report()

            print("\n========== LOW STOCK REPORT ==========")

            if not products:
                print("\nNo low-stock products found.")
                return

            for product in products:
                print("\n----------------------------------------")
                print(f"Product ID: {product['product_id']}")
                print(f"Product Name: {product['product_name']}")
                print(f"SKU: {product['sku']}")
                print(f"Category: {product['category_name']}")
                print(f"Quantity in Stock: {product['quantity_in_stock']}")
                print(f"Reorder Level: {product['reorder_level']}")

            print("\n=======================================")

        except Exception as e:
            print(f"\nError displaying low stock report: {e}")



    def out_of_stock_report(self):
        try:
            products = self.inventory_report_service.get_out_of_stock_report()

            print("\n========== OUT OF STOCK REPORT ==========")

            if not products:
                print("\nNo out-of-stock products found.")
                return

            for product in products:
                print("\n----------------------------------------")
                print(f"Product ID: {product['product_id']}")
                print(f"Product Name: {product['product_name']}")
                print(f"SKU: {product['sku']}")
                print(f"Category: {product['category_name']}")
                print(f"Quantity in Stock: {product['quantity_in_stock']}")

            print("\n========================================")

        except Exception as e:
            print(f"\nError displaying out-of-stock report: {e}")



    def inventory_valuation_report(self):
        try:
            report = self.inventory_report_service.get_inventory_valuation_report()

            print("\n========== INVENTORY VALUATION REPORT ==========")
            print(f"Total Active Products: {report['total_products']}")
            print(f"Total Stock Quantity: {report['total_stock_quantity']}")
            print(f"Total Cost Value: ₹{report['total_cost_value']}")
            print(f"Total Selling Value: ₹{report['total_selling_value']}")
            print("================================================")

        except Exception as e:
            print(f"\nError displaying inventory valuation report: {e}")



    def stock_movement_report(self):
        try:
            movements = self.inventory_report_service.get_stock_movement_report()

            print("\n========== STOCK MOVEMENT REPORT ==========")

            if not movements:
                print("\nNo stock movements found.")
                return

            for movement in movements:
                print("\n----------------------------------------")
                print(f"Movement ID: {movement['movement_id']}")
                print(f"Product Name: {movement['product_name']}")
                print(f"Movement Type: {movement['movement_type']}")
                print(f"Quantity: {movement['quantity']}")
                print(f"Performed By: {movement['username']}")
                print(f"Reference ID: {movement['reference_id']}")
                print(f"Date: {movement['movement_date']}")

            print("\n========================================")

        except Exception as e:
            print(f"\nError displaying stock movement report: {e}")




    def inventory_adjustment_report(self):
        try:
            adjustments = self.inventory_report_service.get_inventory_adjustment_report()

            print("\n========== INVENTORY ADJUSTMENT REPORT ==========")

            if not adjustments:
                print("\nNo inventory adjustments found.")
                return

            for adjustment in adjustments:
                print("\n----------------------------------------")
                print(f"Adjustment ID: {adjustment['adjustment_id']}")
                print(f"Product Name: {adjustment['product_name']}")
                print(f"Adjustment Type: {adjustment['adjustment_type']}")
                print(f"Quantity: {adjustment['quantity']}")
                print(f"Reason: {adjustment['reason']}")
                print(f"Performed By: {adjustment['username']}")
                print(f"Date: {adjustment['adjustment_date']}")

            print("\n================================================")

        except Exception as e:
            print(f"\nError displaying inventory adjustment report: {e}")




    def inventory_reports_menu(self):
        while True:
            print("\n========== INVENTORY REPORTS ==========")
            print("1. Current Stock Report")
            print("2. Low Stock Report")
            print("3. Out-of-Stock Report")
            print("4. Inventory Valuation Report")
            print("5. Stock Movement Report")
            print("6. Inventory Adjustment Report")
            print("0. Back to Main Menu")

            choice = input("\nEnter your choice: ").strip()

            if choice == "1":
                self.current_stock_report()

            elif choice == "2":
                self.low_stock_report()

            elif choice == "3":
                self.out_of_stock_report()

            elif choice == "4":
                self.inventory_valuation_report()

            elif choice == "5":
                self.stock_movement_report()

            elif choice == "6":
                self.inventory_adjustment_report()

            elif choice == "0":
                print("\nReturning to Main Menu...")
                break

            else:
                print("\nInvalid choice. Please try again.")

