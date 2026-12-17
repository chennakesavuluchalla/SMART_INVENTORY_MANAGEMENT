
from repositories.dashboard_repository import DashboardRepository
from repositories.user_repository import UserRepository


class DashboardService:

    def __init__(self):
        self.dashboard_repository = DashboardRepository()
        self.user_repository = UserRepository()

    def authorize_dashboard_access(self, user):

        if user is None or not hasattr(user, "user_id"):
            raise PermissionError("Dashboard access denied.")

        active_user = self.user_repository.get_by_id(user.user_id)

        if active_user is None:
            raise PermissionError("User not found.")

        if not active_user.is_active:
            raise PermissionError("User account is inactive.")

        if active_user.role not in ("ADMIN", "MANAGER"):
            raise PermissionError(
                "Only ADMIN and MANAGER can access the dashboard."
            )

        return active_user

    def get_total_active_products(self, user):
        self.authorize_dashboard_access(user)
        return self.dashboard_repository.get_total_active_products()

    def get_total_inventory_quantity(self, user):
        self.authorize_dashboard_access(user)
        return self.dashboard_repository.get_total_inventory_quantity()

    def get_total_inventory_cost_value(self, user):
        self.authorize_dashboard_access(user)
        return self.dashboard_repository.get_total_inventory_cost_value()

    def get_total_inventory_selling_value(self, user):
        self.authorize_dashboard_access(user)
        return self.dashboard_repository.get_total_inventory_selling_value()

    def get_today_sales_summary(self, user):
        self.authorize_dashboard_access(user)
        return self.dashboard_repository.get_today_sales_summary()

    def get_total_purchases_summary(self, user):
        self.authorize_dashboard_access(user)
        return self.dashboard_repository.get_total_purchases_summary()

    def get_low_stock_alerts(self, user):
        self.authorize_dashboard_access(user)
        return self.dashboard_repository.get_low_stock_alerts()

    def get_top_selling_products(self, user):
        self.authorize_dashboard_access(user)
        return self.dashboard_repository.get_top_selling_products()

    def get_recent_transactions(self, user):
        self.authorize_dashboard_access(user)
        return self.dashboard_repository.get_recent_transactions()
