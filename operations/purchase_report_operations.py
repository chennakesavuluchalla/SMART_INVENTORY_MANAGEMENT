
from datetime import date

from services.purchase_report_service import PurchaseReportService


class PurchaseReportOperations:

    def __init__(self):
        self.purchase_report_service = PurchaseReportService()

    def daily_purchase_summary(self):
        try:
            report_date = input(
                "\nEnter report date (YYYY-MM-DD): "
            ).strip()

            report = self.purchase_report_service.get_daily_purchase_summary(
                report_date
            )

            print("\n========== DAILY PURCHASE SUMMARY ==========")
            print(f"Report Date: {report['purchase_date']}")
            print(f"Total Purchases: {report['total_purchases']}")
            print(
                f"Total Purchase Amount: "
                f"Rs. {report['total_purchase_amount']}"
            )

        except ValueError as error:
            print(f"\nError: {error}")

    def monthly_purchase_summary(self):
        try:
            year = int(input("\nEnter year: "))
            month = int(input("Enter month (1-12): "))

            report = self.purchase_report_service.get_monthly_purchase_summary(
                year, month
            )

            print("\n========== MONTHLY PURCHASE SUMMARY ==========")
            print(f"Year: {report['report_year']}")
            print(f"Month: {report['report_month']}")
            print(f"Total Purchases: {report['total_purchases']}")
            print(
                f"Total Purchase Amount: "
                f"Rs. {report['total_purchase_amount']}"
            )

        except ValueError as error:
            print(f"\nError: {error}")

    def yearly_purchase_summary(self):
        try:
            year = int(input("\nEnter year: "))

            report = self.purchase_report_service.get_yearly_purchase_summary(
                year
            )

            print("\n========== YEARLY PURCHASE SUMMARY ==========")
            print(f"Year: {report['report_year']}")
            print(f"Total Purchases: {report['total_purchases']}")
            print(
                f"Total Purchase Amount: "
                f"Rs. {report['total_purchase_amount']}"
            )

        except ValueError as error:
            print(f"\nError: {error}")

    def product_wise_purchase_report(self):
        try:
            reports = (
                self.purchase_report_service
                .get_product_wise_purchase_report()
            )

            print("\n========== PRODUCT-WISE PURCHASE REPORT ==========")

            if not reports:
                print("No purchase records found.")
                return

            for report in reports:
                print("\n----------------------------------------")
                print(f"Product ID: {report['product_id']}")
                print(f"Product Name: {report['product_name']}")
                print(
                    f"Quantity Purchased: "
                    f"{report['total_quantity_purchased']}"
                )
                print(
                    f"Total Purchase Amount: "
                    f"Rs. {report['total_purchase_amount']}"
                )
                print(
                    f"Average Purchase Cost: "
                    f"Rs. {report['average_purchase_cost']}"
                )

        except Exception as error:
            print(f"\nUnable to generate report: {error}")

    def supplier_wise_purchase_report(self):
        try:
            reports = (
                self.purchase_report_service
                .get_supplier_wise_purchase_report()
            )

            print("\n========== SUPPLIER-WISE PURCHASE REPORT ==========")

            if not reports:
                print("No purchase records found.")
                return

            for report in reports:
                print("\n----------------------------------------")
                print(f"Supplier ID: {report['supplier_id']}")
                print(f"Supplier Name: {report['supplier_name']}")
                print(f"Total Purchases: {report['total_purchases']}")
                print(
                    f"Total Quantity Purchased: "
                    f"{report['total_quantity_purchased']}"
                )
                print(
                    f"Total Purchase Amount: "
                    f"Rs. {report['total_purchase_amount']}"
                )

        except Exception as error:
            print(f"\nUnable to generate report: {error}")

    def purchase_status_summary(self):
        try:
            reports = (
                self.purchase_report_service
                .get_purchase_status_summary()
            )

            print("\n========== PURCHASE STATUS SUMMARY ==========")

            if not reports:
                print("No purchase records found.")
                return

            for report in reports:
                print("\n----------------------------------------")
                print(f"Status: {report['status']}")
                print(f"Total Purchases: {report['total_purchases']}")
                print(
                    f"Total Purchase Amount: "
                    f"Rs. {report['total_purchase_amount']}"
                )

        except Exception as error:
            print(f"\nUnable to generate report: {error}")

    def purchase_report_menu(self):
        while True:
            print("\n========================================")
            print("       PURCHASE REPORTS & ANALYTICS")
            print("========================================")
            print("1. Daily Purchase Summary")
            print("2. Monthly Purchase Summary")
            print("3. Yearly Purchase Summary")
            print("4. Product-wise Purchase Report")
            print("5. Supplier-wise Purchase Report")
            print("6. Purchase Status Summary")
            print("0. Back to Main Menu")

            choice = input("\nEnter your choice: ").strip()

            if choice == "1":
                self.daily_purchase_summary()

            elif choice == "2":
                self.monthly_purchase_summary()

            elif choice == "3":
                self.yearly_purchase_summary()

            elif choice == "4":
                self.product_wise_purchase_report()

            elif choice == "5":
                self.supplier_wise_purchase_report()

            elif choice == "6":
                self.purchase_status_summary()

            elif choice == "0":
                print("\nReturning to Main Menu...")
                break

            else:
                print("\nInvalid choice. Please try again.")
