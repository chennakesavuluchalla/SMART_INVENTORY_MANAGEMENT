
from services.customer_service import CustomerService


class CustomerOperations:

    def __init__(self):
        self.customer_service = CustomerService()

    def add_customer(self, user):

        print("\n========== ADD CUSTOMER ==========")

        customer_name = input("Enter customer name: ")
        phone = input("Enter phone number (optional): ")
        email = input("Enter email (optional): ")
        address = input("Enter address (optional): ")

        try:
            customer_id = self.customer_service.add_customer(
                customer_name, user, phone, email, address
            )

            print("\nCustomer added successfully!")
            print("Customer ID:", customer_id)

        except (PermissionError, ValueError, RuntimeError) as error:
            print("\nError:", error)

    def view_all_customers(self, user):

        print("\n========== ALL CUSTOMERS ==========")

        try:
            customers = self.customer_service.get_all_customers(user)

            if not customers:
                print("\nNo customers found.")
                return

            for customer in customers:
                print("\n" + "-" * 40)
                print(customer.get_customer_details())

        except (PermissionError, ValueError, RuntimeError) as error:
            print("\nError retrieving customers:", error)

    def search_customer(self, user):

        print("\n========== SEARCH CUSTOMER ==========")

        try:
            customer_id = int(input("Enter customer ID: "))

            customer = self.customer_service.get_customer_by_id(
                customer_id, user
            )

            print("\nCustomer found:")
            print(customer.get_customer_details())

        except (PermissionError, ValueError, RuntimeError) as error:
            print("\nError:", error)

    def update_customer(self, user):

        print("\n========== UPDATE CUSTOMER ==========")

        try:
            customer_id = int(input("Enter customer ID: "))

            customer = self.customer_service.get_customer_by_id(
                customer_id, user
            )

            print("\nCurrent customer details:")
            print(customer.get_customer_details())

            print("\nEnter updated details:")

            customer_name = input("Customer name: ")
            phone = input("Phone number (optional): ")
            email = input("Email (optional): ")
            address = input("Address (optional): ")

            updated = self.customer_service.update_customer(
                customer_id, customer_name, user,
                phone, email, address
            )

            if updated:
                print("\nCustomer updated successfully!")
            else:
                print("\nCustomer could not be updated.")

        except (PermissionError, ValueError, RuntimeError) as error:
            print("\nError:", error)

    def deactivate_customer(self, user):

        print("\n========== DEACTIVATE CUSTOMER ==========")

        try:
            customer_id = int(input("Enter customer ID: "))

            customer = self.customer_service.get_customer_by_id(
                customer_id, user
            )

            print("\nCustomer details:")
            print(customer.get_customer_details())

            confirmation = input(
                "\nAre you sure you want to deactivate this customer? (yes/no): "
            ).strip().lower()

            if confirmation == "yes":

                result = self.customer_service.deactivate_customer(
                    customer_id, user
                )

                if result:
                    print("\nCustomer deactivated successfully!")
                else:
                    print("\nCustomer could not be deactivated.")

            else:
                print("\nDeactivation cancelled.")

        except (PermissionError, ValueError, RuntimeError) as error:
            print("\nError:", error)

    def view_active_customers(self, user):

        print("\n========== ACTIVE CUSTOMERS ==========")

        try:
            customers = self.customer_service.get_active_customers(user)

            if not customers:
                print("\nNo active customers found.")
                return

            for customer in customers:
                print("\n" + "-" * 40)
                print(customer.get_customer_details())

        except (PermissionError, ValueError, RuntimeError) as error:
            print("\nError retrieving active customers:", error)
