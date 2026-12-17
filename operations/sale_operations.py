
from services.sale_service import SaleService


class SaleOperations:

    def __init__(self):
        self.sale_service = SaleService()

    # --------------------------------
    # CREATE SALE
    # --------------------------------

    def create_sale(self, user):

        print("\n========== CREATE NEW SALE ==========")

        try:
            customer_input = input(
                "Enter Customer ID (press Enter for Guest Sale): "
            ).strip()

            customer_id = (
                int(customer_input) if customer_input else None
            )

            payment_method = input(
                "Enter Payment Method (CASH/CARD/UPI/BANK_TRANSFER): "
            ).strip()

            items = []

            while True:

                product_id = int(input("Enter Product ID: "))
                quantity = int(input("Enter Quantity: "))

                items.append({
                    "product_id": product_id,
                    "quantity": quantity
                })

                another = input(
                    "Add another product? (yes/no): "
                ).strip().lower()

                if another != "yes":
                    break

            notes = input("Enter Notes (optional): ").strip()
            notes = notes if notes else None

            sale_id = self.sale_service.create_sale(
                customer_id,
                user.user_id,
                items,
                payment_method,
                notes
            )

            print("\nSale created successfully!")
            print("Sale ID:", sale_id)

        except ValueError as error:
            print("\nError:", error)

        except Exception as error:
            print("\nUnexpected error:", error)

    # --------------------------------
    # VIEW ALL SALES
    # ADMIN AND MANAGER ONLY
    # --------------------------------

    def view_all_sales(self, user):

        print("\n========== ALL SALES ==========")

        try:
            sales = self.sale_service.get_all_sales(user)

            if not sales:
                print("\nNo sales records found.")
                return

            for sale in sales:
                print("\n" + "-" * 40)
                print(sale.get_sale_details())

        except Exception as error:
            print("\nError:", error)

    # --------------------------------
    # SEARCH SALE
    # ADMIN AND MANAGER ONLY
    # --------------------------------

    def search_sale(self, user):

        print("\n========== SEARCH SALE ==========")

        try:
            sale_id = int(input("Enter Sale ID: "))

            sale = self.sale_service.get_sale_by_id(
                sale_id,
                user
            )

            print("\n" + sale.get_sale_details())

        except ValueError as error:
            print("\nError:", error)

        except Exception as error:
            print("\nUnexpected error:", error)

    # --------------------------------
    # VIEW SALES BY CUSTOMER
    # ADMIN AND MANAGER ONLY
    # --------------------------------

    def view_sales_by_customer(self, user):

        print("\n========== SALES BY CUSTOMER ==========")

        try:
            customer_id = int(input("Enter Customer ID: "))

            sales = self.sale_service.get_sales_by_customer(
                customer_id,
                user
            )

            if not sales:
                print("\nNo sales found for this customer.")
                return

            for sale in sales:
                print("\n" + "-" * 40)
                print(sale.get_sale_details())

        except ValueError as error:
            print("\nError:", error)

        except Exception as error:
            print("\nUnexpected error:", error)

    # --------------------------------
    # VIEW SALES BY STATUS
    # ADMIN AND MANAGER ONLY
    # --------------------------------

    def view_sales_by_status(self, user):

        print("\n========== SALES BY STATUS ==========")

        try:
            status = input(
                "Enter Status (COMPLETED/CANCELLED/REFUNDED): "
            ).strip()

            sales = self.sale_service.get_sales_by_status(
                status,
                user
            )

            if not sales:
                print("\nNo sales found with this status.")
                return

            for sale in sales:
                print("\n" + "-" * 40)
                print(sale.get_sale_details())

        except ValueError as error:
            print("\nError:", error)

        except Exception as error:
            print("\nUnexpected error:", error)
