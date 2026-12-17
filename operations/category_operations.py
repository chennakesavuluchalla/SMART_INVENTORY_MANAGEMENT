
from models.category import Category
from services.category_service import CategoryService


class CategoryOperations:

    def __init__(self):
        self.category_service = CategoryService()

    # ================= ADD CATEGORY =================

    def add_category(self, user):

        print("\n--- Add New Category ---")

        category_name = input("Enter category name: ").strip()
        description = input("Enter category description: ").strip()

        if description == "":
            description = None

        category = Category(
            category_id=None,
            category_name=category_name,
            description=description,
            is_active=1
        )

        try:
            category_id = self.category_service.add_category(
                category, user
            )

            print("\nCategory added successfully!")
            print("New Category ID:", category_id)

        except (ValueError, PermissionError, RuntimeError) as error:
            print("\nError:", error)

    # ================= VIEW ALL CATEGORIES =================

    def view_all_categories(self, user):

        print("\n--- All Categories ---")

        try:
            categories = self.category_service.get_all_categories(user)

            if not categories:
                print("No categories found.")
                return

            for category in categories:
                print("\n" + category.get_category_details())
                print("-" * 40)

        except (PermissionError, RuntimeError) as error:
            print("\nError:", error)

    # ================= SEARCH CATEGORY =================

    def search_category(self, user):

        print("\n--- Search Category ---")

        try:
            category_id = int(input("Enter category ID: "))

            category = self.category_service.get_category(
                category_id, user
            )

            print("\nCategory found!")
            print(category.get_category_details())

        except ValueError as error:
            print("\nError:", error)

        except (PermissionError, RuntimeError) as error:
            print("\nError:", error)

    # ================= UPDATE CATEGORY =================

    def update_category(self, user):

        print("\n--- Update Category ---")

        try:
            category_id = int(input("Enter category ID: "))

            category = self.category_service.get_category(
                category_id, user
            )

            print("\nCurrent Category Details:")
            print(category.get_category_details())

            category_name = input(
                "\nEnter new category name: "
            ).strip()

            description = input(
                "Enter new category description: "
            ).strip()

            if description == "":
                description = None

            category.category_name = category_name
            category.description = description

            self.category_service.update_category(category, user)

            print("\nCategory updated successfully!")

        except ValueError as error:
            print("\nError:", error)

        except (PermissionError, RuntimeError) as error:
            print("\nError:", error)

    # ================= DELETE CATEGORY =================

    def delete_category(self, user):

        print("\n--- Delete Category ---")

        try:
            category_id = int(input("Enter category ID: "))

            category = self.category_service.get_category(
                category_id, user
            )

            print("\nCategory to be deactivated:")
            print(category.get_category_details())

            confirmation = input(
                "\nAre you sure you want to deactivate this category? (yes/no): "
            ).strip().lower()

            if confirmation == "yes":

                self.category_service.delete_category(
                    category_id, user
                )

                print("\nCategory deactivated successfully!")

            else:
                print("\nCategory deactivation cancelled.")

        except ValueError as error:
            print("\nError:", error)

        except (PermissionError, RuntimeError) as error:
            print("\nError:", error)

    # ================= VIEW ACTIVE CATEGORIES =================

    def view_active_categories(self, user):

        print("\n--- Active Categories ---")

        try:
            categories = self.category_service.get_active_categories(user)

            if not categories:
                print("No active categories found.")
                return

            for category in categories:
                print("\n" + category.get_category_details())
                print("-" * 40)

        except (PermissionError, RuntimeError) as error:
            print("\nError:", error)
            
    
    # ================= REACTIVATE CATEGORY =================

    def reactivate_category(self, user):

        print("\n--- Reactivate Category ---")

        try:
            category_id = int(input("Enter category ID to reactivate: "))

            result = self.category_service.reactivate_category(
                category_id, user
            )

            if result:
                print("\nCategory reactivated successfully!")
            else:
                print("\nCategory could not be reactivated.")

        except (ValueError, PermissionError, RuntimeError) as error:
            print("\nError:", error)

