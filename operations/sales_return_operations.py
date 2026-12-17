
from services.sales_return_service import SalesReturnService


class SalesReturnOperations:

    def __init__(self):
        self.return_service = SalesReturnService()

    # Process sales return
    def process_sales_return(self, user):

        print("\n========== PROCESS SALES RETURN ==========")

        try:
            sale_id = int(input("Enter Sale ID: "))

            items = []

            while True:

                sale_item_id = int(
                    input("Enter Sale Item ID: ")
                )

                quantity = int(
                    input("Enter Return Quantity: ")
                )

                items.append({
                    "sale_item_id": sale_item_id,
                    "quantity": quantity
                })

                choice = input(
                    "Add another returned product? (y/n): "
                ).strip().lower()

                if choice != "y":
                    break

            refund_method = input(
                "Enter Refund Method (CASH/CARD/UPI/BANK_TRANSFER): "
            )

            reason = input("Enter Return Reason: ").strip()
            notes = input("Enter Additional Notes: ").strip()

            return_id = self.return_service.process_return(
                sale_id=sale_id,
                user_id=user.user_id,
                items=items,
                refund_method=refund_method,
                reason=reason or None,
                notes=notes or None
            )

            print("\nSales return processed successfully!")
            print("Return ID:", return_id)

        except ValueError as error:
            print("\nError:", error)

        except PermissionError as error:
            print("\nAccess denied:", error)

        except Exception as error:
            print("\nUnexpected error:", error)

    # View all returns
    def view_all_returns(self, user):

        print("\n========== ALL SALES RETURNS ==========")

        try:
            returns = self.return_service.get_all_returns(user)

            if not returns:
                print("\nNo sales returns found.")
                return

            for sales_return in returns:

                print("\n--------------------------------------")
                print("Return ID      :", sales_return.return_id)
                print("Sale ID        :", sales_return.sale_id)
                print("User ID        :", sales_return.user_id)
                print("Return Date    :", sales_return.return_date)
                print("Refund Amount  :", sales_return.total_refund)
                print("Refund Method  :", sales_return.refund_method)
                print("Status         :", sales_return.status)
                print("Reason         :", sales_return.reason)

        except PermissionError as error:
            print("\nAccess denied:", error)

        except Exception as error:
            print("\nError:", error)

    # Search sales return
    def search_sales_return(self, user):

        print("\n========== SEARCH SALES RETURN ==========")

        try:
            return_id = int(input("Enter Return ID: "))

            sales_return = self.return_service.get_return_by_id(
                return_id, user
            )

            print("\n========== SALES RETURN DETAILS ==========")
            print("Return ID     :", sales_return.return_id)
            print("Sale ID       :", sales_return.sale_id)
            print("User ID       :", sales_return.user_id)
            print("Return Date   :", sales_return.return_date)
            print("Refund Amount :", sales_return.total_refund)
            print("Refund Method :", sales_return.refund_method)
            print("Status        :", sales_return.status)
            print("Reason        :", sales_return.reason)
            print("Notes         :", sales_return.notes)

        except PermissionError as error:
            print("\nAccess denied:", error)

        except ValueError as error:
            print("\nError:", error)

        except Exception as error:
            print("\nUnexpected error:", error)
