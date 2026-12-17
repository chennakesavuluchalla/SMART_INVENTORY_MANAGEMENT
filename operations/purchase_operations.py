
from services.purchase_service import PurchaseService


class PurchaseOperations:

    def __init__(self):
        self.purchase_service = PurchaseService()

    # --------------------------------
    # VIEW ALL PURCHASES
    # --------------------------------

    def view_all_purchases(self, user):

        print("\n--- All Purchases ---")

        try:
            purchases = self.purchase_service.get_all_purchases(user)

            if not purchases:
                print("No purchases found.")
                return

            for purchase in purchases:
                print("\n" + purchase.get_purchase_details())
                print("-" * 40)

        except (PermissionError, ValueError, RuntimeError) as error:
            print("\nError retrieving purchases:", error)

    # --------------------------------
    # SEARCH PURCHASE
    # --------------------------------

    def search_purchase(self, user):

        print("\n--- Search Purchase ---")

        try:
            purchase_id = int(input("Enter purchase ID: "))

            purchase = self.purchase_service.get_purchase_by_id(
                purchase_id, user
            )

            print("\nPurchase found!")
            print(purchase.get_purchase_details())

        except (PermissionError, ValueError, RuntimeError) as error:
            print("\nError:", error)

    # --------------------------------
    # VIEW PURCHASES BY SUPPLIER
    # --------------------------------

    def view_purchases_by_supplier(self, user):

        print("\n--- Purchases by Supplier ---")

        try:
            supplier_id = int(input("Enter supplier ID: "))

            purchases = self.purchase_service.get_purchases_by_supplier(
                supplier_id, user
            )

            if not purchases:
                print("No purchases found for this supplier.")
                return

            for purchase in purchases:
                print("\n" + purchase.get_purchase_details())
                print("-" * 40)

        except (PermissionError, ValueError, RuntimeError) as error:
            print("\nError:", error)

    # --------------------------------
    # VIEW PURCHASES BY STATUS
    # --------------------------------

    def view_purchases_by_status(self, user):

        print("\n--- Purchases by Status ---")

        try:
            print("\nAvailable Statuses:")
            print("1. PENDING")
            print("2. COMPLETED")
            print("3. CANCELLED")

            choice = input("Enter your choice: ").strip()

            status_options = {
                "1": "PENDING",
                "2": "COMPLETED",
                "3": "CANCELLED"
            }

            status = status_options.get(choice)

            if status is None:
                print("Invalid choice.")
                return

            purchases = self.purchase_service.get_purchases_by_status(
                status, user
            )

            if not purchases:
                print("No purchases found with this status.")
                return

            for purchase in purchases:
                print("\n" + purchase.get_purchase_details())
                print("-" * 40)

        except (PermissionError, ValueError, RuntimeError) as error:
            print("\nError retrieving purchases:", error)

    # --------------------------------
    # CANCEL PURCHASE
    # --------------------------------

    def cancel_purchase(self, user):

        print("\n--- Cancel Purchase ---")

        try:
            purchase_id = int(input("Enter purchase ID to cancel: "))

            # Authorization happens inside the service before reading.
            purchase = self.purchase_service.get_purchase_by_id(
                purchase_id, user
            )

            print("\nPurchase Details:")
            print(purchase.get_purchase_details())

            confirmation = input(
                "\nAre you sure you want to cancel this purchase? (yes/no): "
            ).strip().lower()

            if confirmation == "yes":

                result = self.purchase_service.cancel_purchase(
                    purchase_id, user
                )

                if result:
                    print("\nPurchase cancelled successfully!")
                else:
                    print("\nPurchase could not be cancelled.")

            else:
                print("\nCancellation aborted.")

        except (PermissionError, ValueError, RuntimeError) as error:
            print("\nError:", error)

    # --------------------------------
    # CREATE PURCHASE
    # --------------------------------

    def create_purchase(self, user):

        print("\n--- Create New Purchase ---")

        try:
            supplier_id = int(input("Enter supplier ID: "))

            user_id = user.user_id

            items = []

            while True:

                print("\nEnter Purchase Item Details")

                product_id = int(input("Enter product ID: "))
                quantity = int(input("Enter quantity: "))
                unit_cost = input("Enter unit cost: ")

                items.append({
                    "product_id": product_id,
                    "quantity": quantity,
                    "unit_cost": unit_cost
                })

                more_items = input(
                    "\nAdd another product? (yes/no): "
                )

                if more_items.lower() != "yes":
                    break

            notes = input("Enter purchase notes: ")

            purchase_id = self.purchase_service.create_purchase(
                supplier_id=supplier_id,
                user_id=user_id,
                items=items,
                notes=notes
            )

            print("\nPurchase created successfully!")
            print("Purchase ID:", purchase_id)

        except (PermissionError, ValueError, RuntimeError) as error:
            print("\nError:", error)
