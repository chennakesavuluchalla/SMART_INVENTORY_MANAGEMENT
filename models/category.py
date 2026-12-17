
class Category:

    def __init__(self, category_id, category_name, description, is_active):

        self.category_id = category_id
        self.category_name = category_name
        self.description = description
        self.is_active = is_active

    def is_category_active(self):
        return bool(self.is_active)

    def get_category_details(self):

        return (
            f"Category ID: {self.category_id}\n"
            f"Category Name: {self.category_name}\n"
            f"Description: {self.description}\n"
            f"Active: {self.is_category_active()}"
        )
