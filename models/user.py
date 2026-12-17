class User:
    def __init__(self, user_id, username, full_name, email, role, is_active):
        self.user_id = user_id
        self.username = username
        self.full_name = full_name
        self.email = email
        self.role = role
        self.is_active = is_active

    def is_account_active(self):
        return self.is_active

    def is_admin(self):
        return self.role == "ADMIN"

    def is_manager(self):
        return self.role == "MANAGER"

    def is_employee(self):
        return self.role == "EMPLOYEE"

    def get_display_name(self):
        return f"{self.full_name} (@{self.username})"
