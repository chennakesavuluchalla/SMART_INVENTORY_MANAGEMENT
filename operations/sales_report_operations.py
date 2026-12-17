
from services.sales_report_service import SalesReportService


class SalesReportOperations:

    def __init__(self):
        self.report_service = SalesReportService()

    # 1. Daily Sales Report
    def view_daily_sales_report(self):

        report_date = input(
            "\nEnter report date (YYYY-MM-DD): "
        ).strip()

        try:
            report = self.report_service.get_daily_sales_summary(
                report_date
            )

            print("\n========== DAILY SALES REPORT ==========")
            print("Date:", report["sale_date"])
            print("Total Sales:", report["total_sales"])
            print("Gross Sales: ₹", report["gross_sales"])
            print("Total Refunds: ₹", report["total_refunds"])
            print("Net Sales: ₹", report["net_sales"])
            print("========================================")

        except ValueError as error:
            print("\nError:", error)

        except Exception as error:
            print("\nUnable to generate daily sales report:", error)

    # 2. Monthly Sales Report
    def view_monthly_sales_report(self):

        try:
            year = int(input("\nEnter year (YYYY): "))
            month = int(input("Enter month (1-12): "))

            report = self.report_service.get_monthly_sales_summary(
                year, month
            )

            print("\n========== MONTHLY SALES REPORT ==========")
            print("Year:", report["report_year"])
            print("Month:", report["report_month"])
            print("Total Sales:", report["total_sales"])
            print("Gross Sales: ₹", report["gross_sales"])
            print("Total Refunds: ₹", report["total_refunds"])
            print("Net Sales: ₹", report["net_sales"])
            print("==========================================")

        except ValueError as error:
            print("\nInvalid input:", error)

        except Exception as error:
            print("\nUnable to generate monthly sales report:", error)

    # 3. Yearly Sales Report
    def view_yearly_sales_report(self):

        try:
            year = int(input("\nEnter year (YYYY): "))

            report = self.report_service.get_yearly_sales_summary(
                year
            )

            print("\n========== YEARLY SALES REPORT ==========")
            print("Year:", report["report_year"])
            print("Total Sales:", report["total_sales"])
            print("Gross Sales: ₹", report["gross_sales"])
            print("Total Refunds: ₹", report["total_refunds"])
            print("Net Sales: ₹", report["net_sales"])
            print("=========================================")

        except ValueError as error:
            print("\nInvalid input:", error)

        except Exception as error:
            print("\nUnable to generate yearly sales report:", error)

    # 4. Product-wise Sales Report
    
    def view_product_wise_sales_report(self):

        try:
            reports = self.report_service.get_product_wise_sales_report()

            print("\n========== PRODUCT-WISE SALES REPORT ==========")

            if not reports:
                print("No sales records found.")
                return

            for report in reports:
                print("\nProduct ID:", report["product_id"])
                print("Product Name:", report["product_name"])
                print("Gross Quantity Sold:", report["gross_quantity_sold"])
                print("Quantity Returned:", report["total_quantity_returned"])
                print("Net Quantity Sold:", report["total_quantity_sold"])
                print("Gross Revenue: ₹", report["gross_revenue"])
                print("Total Refunded: ₹", report["total_refunded"])
                print("Net Revenue: ₹", report["total_revenue"])
                print("----------------------------------------------")

        except Exception as error:
            print("\nUnable to generate product-wise report:", error)

    # 5. Payment Method Report
    
    def view_payment_method_report(self):

        try:
            reports = self.report_service.get_payment_method_report()

            print("\n========== PAYMENT METHOD REPORT ==========")

            if not reports:
                print("No sales records found.")
                return

            for report in reports:
                print("\nPayment Method:", report["payment_method"])
                print("Number of Sales:", report["total_sales"])
                print("Gross Revenue: ₹", report["gross_revenue"])
                print("Total Refunded: ₹", report["total_refunded"])
                print("Net Revenue: ₹", report["total_revenue"])
                print("-------------------------------------------")

        except Exception as error:
            print("\nUnable to generate payment method report:", error)

    # 6. Sales Return Summary
    def view_sales_return_summary(self):

        try:
            report = self.report_service.get_sales_return_summary()

            print("\n========== SALES RETURN SUMMARY ==========")
            print("Total Returns:", report["total_returns"])
            print("Total Refund Amount: ₹", report["total_refund_amount"])
            print("Total Quantity Returned:", report["total_quantity_returned"])
            print("==========================================")

        except Exception as error:
            print("\nUnable to generate sales return summary:", error)

    # 7. Net Sales Summary
    def view_net_sales_summary(self):

        try:
            report = self.report_service.get_net_sales_summary()

            print("\n========== NET SALES SUMMARY ==========")
            print("Gross Sales: ₹", report["gross_sales"])
            print("Total Refunds: ₹", report["total_refunds"])
            print("Net Sales: ₹", report["net_sales"])
            print("=======================================")

        except Exception as error:
            print("\nUnable to generate net sales summary:", error)

    # Sales Reports Menu
    def sales_report_menu(self):

        while True:

            print("\n========== SALES REPORTS & ANALYTICS ==========")
            print("1. Daily Sales Report")
            print("2. Monthly Sales Report")
            print("3. Yearly Sales Report")
            print("4. Product-wise Sales Report")
            print("5. Payment Method Report")
            print("6. Sales Return Summary")
            print("7. Net Sales Summary")
            print("0. Back to Main Menu")

            choice = input("\nEnter your choice: ").strip()

            if choice == "1":
                self.view_daily_sales_report()

            elif choice == "2":
                self.view_monthly_sales_report()

            elif choice == "3":
                self.view_yearly_sales_report()

            elif choice == "4":
                self.view_product_wise_sales_report()

            elif choice == "5":
                self.view_payment_method_report()

            elif choice == "6":
                self.view_sales_return_summary()

            elif choice == "7":
                self.view_net_sales_summary()

            elif choice == "0":
                print("\nReturning to main menu...")
                break

            else:
                print("\nInvalid choice. Please try again.")
