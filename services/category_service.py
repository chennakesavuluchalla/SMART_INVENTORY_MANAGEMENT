
from repositories.category_repository import CategoryRepository
from repositories.user_repository import UserRepository


class CategoryService:

    def __init__(self):
        self.category_repository = CategoryRepository()
        self.user_repository = UserRepository()

    # ================= AUTHORIZATION =================

    def authorize_category_access(self, user):

        if user is None or not hasattr(user, "user_id"):
            raise PermissionError("Authentication required.")

        active_user = self.user_repository.get_by_id(user.user_id)

        if active_user is None or not active_user.is_active:
            raise PermissionError(
                "User account is inactive or invalid."
            )

        if not (
            active_user.is_admin()
            or active_user.is_manager()
        ):
            raise PermissionError(
                "You do not have permission to manage categories."
            )

        return True

    # ================= VALIDATION =================

    def validate_category(self, category):

        if not category.category_name.strip():
            raise ValueError("Category name cannot be empty.")

        if len(category.category_name) > 100:
            raise ValueError(
                "Category name cannot exceed 100 characters."
            )

        if category.description is not None:
            if len(category.description) > 1000:
                raise ValueError("Category description is too long.")

        return True

    # ================= ADD CATEGORY =================

    def add_category(self, category, user):

        self.authorize_category_access(user)

        self.validate_category(category)

        existing_categories = self.category_repository.get_all()

        for existing_category in existing_categories:
            if (
                existing_category.category_name.lower()
                == category.category_name.lower()
                and existing_category.is_category_active()
            ):
                raise ValueError("Category already exists.")

        category_id = self.category_repository.add_category(category)

        return category_id

    # ================= UPDATE CATEGORY =================

    def update_category(self, category, user):

        self.authorize_category_access(user)

        if category.category_id is None:
            raise ValueError("Category ID is required.")

        self.validate_category(category)

        existing_category = self.category_repository.get_by_id(
            category.category_id
        )

        if existing_category is None:
            raise ValueError("Category does not exist.")

        if not existing_category.is_category_active():
            raise ValueError(
                "Inactive categories cannot be updated."
            )

        all_categories = self.category_repository.get_all()

        for item in all_categories:
            if (
                item.category_id != category.category_id
                and item.category_name.lower()
                == category.category_name.lower()
                and item.is_category_active()
            ):
                raise ValueError("Category already exists.")

        return self.category_repository.update_category(category)

    # ================= DELETE CATEGORY =================

    def delete_category(self, category_id, user):

        self.authorize_category_access(user)

        if category_id is None:
            raise ValueError("Category ID is required.")

        category = self.category_repository.get_by_id(category_id)

        if category is None:
            raise ValueError("Category does not exist.")

        if not category.is_category_active():
            raise ValueError("Category is already inactive.")

        return self.category_repository.delete_category(category_id)
    
    
    # ================= REACTIVATE CATEGORY =================

    def reactivate_category(self, category_id, user):

        self.authorize_category_access(user)

        if category_id is None:
            raise ValueError("Category ID is required.")

        category = self.category_repository.get_by_id(category_id)

        if category is None:
            raise ValueError("Category does not exist.")

        if category.is_category_active():
            raise ValueError("Category is already active.")

        return self.category_repository.reactivate_category(category_id)


    # ================= GET CATEGORY =================

    def get_category(self, category_id, user):

        self.authorize_category_access(user)

        if category_id is None:
            raise ValueError("Category ID is required.")

        category = self.category_repository.get_by_id(category_id)

        if category is None:
            raise ValueError("Category does not exist.")

        return category

    # ================= GET ALL CATEGORIES =================

    def get_all_categories(self, user):

        self.authorize_category_access(user)

        return self.category_repository.get_all()

    # ================= GET ACTIVE CATEGORIES =================

    def get_active_categories(self, user):

        self.authorize_category_access(user)

        categories = self.category_repository.get_all()

        active_categories = []

        for category in categories:
            if category.is_category_active():
                active_categories.append(category)

        return active_categories
