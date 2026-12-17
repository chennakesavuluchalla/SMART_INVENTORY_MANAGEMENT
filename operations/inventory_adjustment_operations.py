
from services.inventory_adjustment_service import (
    InventoryAdjustmentService
)


class InventoryAdjustmentOperations:

    def __init__(self):
        self.adjustment_service = InventoryAdjustmentService()

    def increase_stock(self, user_id):
        print("\n--- Increase Inventory Stock ---")

        try:
            product_id = int(input("Enter Product ID: "))
            quantity = int(input("Enter quantity to increase: "))
            reason = input("Enter reason: ").strip()
            notes = input("Enter notes (optional): ").strip()

            adjustment_id = self.adjustment_service.create_adjustment(
                product_id=product_id,
                user_id=user_id,
                adjustment_type="INCREASE",
                quantity=quantity,
                reason=reason,
                notes=notes if notes else None
            )

            print("\nStock increased successfully!")
            print("Adjustment ID:", adjustment_id)

        except ValueError as error:
            print("\nError:", error)

        except PermissionError as error:
            print("\nAccess denied:", error)

        except Exception as error:
            print("\nUnexpected error:", error)

    def decrease_stock(self, user_id):
        print("\n--- Decrease Inventory Stock ---")

        try:
            product_id = int(input("Enter Product ID: "))
            quantity = int(input("Enter quantity to decrease: "))
            reason = input("Enter reason: ").strip()
            notes = input("Enter notes (optional): ").strip()

            adjustment_id = self.adjustment_service.create_adjustment(
                product_id=product_id,
                user_id=user_id,
                adjustment_type="DECREASE",
                quantity=quantity,
                reason=reason,
                notes=notes if notes else None
            )

            print("\nStock decreased successfully!")
            print("Adjustment ID:", adjustment_id)

        except ValueError as error:
            print("\nError:", error)

        except PermissionError as error:
            print("\nAccess denied:", error)

        except Exception as error:
            print("\nUnexpected error:", error)

    def view_all_adjustments(self, user_id):
        print("\n--- Inventory Adjustment History ---")

        try:
            adjustments = self.adjustment_service.get_all_adjustments(
                user_id
            )

            if not adjustments:
                print("No inventory adjustments found.")
                return

            print(
                f"\n{'ID':<8}"
                f"{'Product ID':<13}"
                f"{'User ID':<10}"
                f"{'Type':<12}"
                f"{'Quantity':<10}"
                f"{'Reason':<30}"
            )

            print("-" * 83)

            for adjustment in adjustments:
                print(
                    f"{adjustment.adjustment_id:<8}"
                    f"{adjustment.product_id:<13}"
                    f"{adjustment.user_id:<10}"
                    f"{adjustment.adjustment_type:<12}"
                    f"{adjustment.quantity:<10}"
                    f"{adjustment.reason[:28]:<30}"
                )

        except PermissionError as error:
            print("\nAccess denied:", error)

        except Exception as error:
            print("\nError retrieving adjustments:", error)

    def search_adjustment(self, user_id):
        print("\n--- Search Inventory Adjustment ---")

        try:
            adjustment_id = int(input("Enter Adjustment ID: "))

            adjustment = self.adjustment_service.get_adjustment_by_id(
                adjustment_id,
                user_id
            )

            if adjustment is None:
                print("Inventory adjustment not found.")
                return

            print("\nAdjustment Details")
            print("-------------------------")

            for key, value in adjustment.get_adjustment_details().items():
                print(f"{key}: {value}")

        except PermissionError as error:
            print("\nAccess denied:", error)

        except ValueError as error:
            print("\nError:", error)

        except Exception as error:
            print("\nUnexpected error:", error)

    def inventory_adjustment_menu(self, user_id):
        while True:
            print("\n========== INVENTORY ADJUSTMENT MANAGEMENT ==========")
            print("1. Increase Stock")
            print("2. Decrease Stock")
            print("3. View All Adjustments")
            print("4. Search Adjustment")
            print("0. Back to Main Menu")

            choice = input("Enter your choice: ").strip()

            if choice == "1":
                self.increase_stock(user_id)

            elif choice == "2":
                self.decrease_stock(user_id)

            elif choice == "3":
                self.view_all_adjustments(user_id)

            elif choice == "4":
                self.search_adjustment(user_id)

            elif choice == "0":
                print("Returning to main menu...")
                break

            else:
                print("Invalid choice. Please try again.")
