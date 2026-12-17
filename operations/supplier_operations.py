
from models.supplier import Supplier
from services.supplier_service import SupplierService


class SupplierOperations:

    def __init__(self):
        self.supplier_service = SupplierService()
        print("Supplier Operations initialized successfully!")

    # ---------------- ADD SUPPLIER ----------------

    def add_supplier(self, user):

        print("\n--- Add New Supplier ---")

        supplier_name = input("Enter supplier name: ")
        contact_person = input("Enter contact person: ")
        phone = input("Enter phone number: ")
        email = input("Enter email: ")
        address = input("Enter address: ")

        supplier = Supplier(
            supplier_id=None,
            supplier_name=supplier_name,
            contact_person=contact_person,
            phone=phone,
            email=email,
            address=address,
            is_active=1
        )

        try:
            supplier_id = self.supplier_service.add_supplier(
                supplier, user
            )

            print("\nSupplier added successfully!")
            print("New Supplier ID:", supplier_id)

        except (PermissionError, ValueError, RuntimeError) as error:
            print("\nError:", error)

    # ---------------- VIEW ALL SUPPLIERS ----------------

    def view_all_suppliers(self, user):

        print("\n--- All Suppliers ---")

        try:
            suppliers = self.supplier_service.get_all_suppliers(user)

            if not suppliers:
                print("No suppliers found.")
                return

            for supplier in suppliers:
                print("\n" + supplier.get_supplier_details())
                print("-" * 40)

        except (PermissionError, ValueError, RuntimeError) as error:
            print("Error retrieving suppliers:", error)

    # ---------------- SEARCH SUPPLIER ----------------

    def search_supplier(self, user):

        print("\n--- Search Supplier ---")

        try:
            supplier_id = int(input("Enter supplier ID: "))

            supplier = self.supplier_service.get_supplier(
                supplier_id, user
            )

            print("\nSupplier found!")
            print(supplier.get_supplier_details())

        except (PermissionError, ValueError, RuntimeError) as error:
            print("\nError:", error)

    # ---------------- UPDATE SUPPLIER ----------------

    def update_supplier(self, user):

        print("\n--- Update Supplier ---")

        try:
            supplier_id = int(input("Enter supplier ID to update: "))

            supplier = self.supplier_service.get_supplier(
                supplier_id, user
            )

            print("\nCurrent Supplier Details:")
            print(supplier.get_supplier_details())

            print("\nEnter the new details:")

            supplier.supplier_name = input("Enter new supplier name: ")
            supplier.contact_person = input("Enter new contact person: ")
            supplier.phone = input("Enter new phone number: ")
            supplier.email = input("Enter new email: ")
            supplier.address = input("Enter new address: ")

            result = self.supplier_service.update_supplier(
                supplier, user
            )

            if result > 0:
                print("\nSupplier updated successfully!")
            else:
                print("\nNo changes were made.")

        except (PermissionError, ValueError, RuntimeError) as error:
            print("\nError:", error)

    # ---------------- DEACTIVATE SUPPLIER ----------------

    def delete_supplier(self, user):

        print("\n--- Deactivate Supplier ---")

        try:
            supplier_id = int(input("Enter supplier ID to deactivate: "))

            supplier = self.supplier_service.get_supplier(
                supplier_id, user
            )

            print("\nSupplier Details:")
            print(supplier.get_supplier_details())

            confirmation = input(
                "\nAre you sure you want to deactivate this supplier? (yes/no): "
            )

            if confirmation.lower() == "yes":

                result = self.supplier_service.delete_supplier(
                    supplier_id, user
                )

                if result > 0:
                    print("\nSupplier deactivated successfully!")
                else:
                    print("\nSupplier could not be deactivated.")

            else:
                print("\nDeactivation cancelled.")

        except (PermissionError, ValueError, RuntimeError) as error:
            print("\nError:", error)

    # ---------------- VIEW ACTIVE SUPPLIERS ----------------

    def view_active_suppliers(self, user):

        print("\n--- Active Suppliers ---")

        try:
            suppliers = self.supplier_service.get_active_suppliers(user)

            if not suppliers:
                print("No active suppliers found.")
                return

            for supplier in suppliers:
                print("\n" + supplier.get_supplier_details())
                print("-" * 40)

        except (PermissionError, ValueError, RuntimeError) as error:
            print("Error retrieving active suppliers:", error)
