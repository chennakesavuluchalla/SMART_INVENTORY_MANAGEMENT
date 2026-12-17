
from repositories.audit_log_repository import AuditLogRepository
from repositories.user_repository import UserRepository


class AuditLogService:

    def __init__(self):
        self.audit_log_repository = AuditLogRepository()
        self.user_repository = UserRepository()

    def authorize_audit_log_access(self, user):

        if user is None or not hasattr(user, "user_id"):
            raise PermissionError("Authentication required.")

        active_user = self.user_repository.get_by_id(user.user_id)

        if active_user is None or not active_user.is_active:
            raise PermissionError("User account is inactive or invalid.")

        if not (active_user.is_admin() or active_user.is_manager()):
            raise PermissionError(
                "You do not have permission to access audit logs."
            )

    def get_all_logs(self, user):
        self.authorize_audit_log_access(user)
        return self.audit_log_repository.get_all_logs()

    def get_log_by_id(self, log_id, user):
        self.authorize_audit_log_access(user)

        if not isinstance(log_id, int) or log_id <= 0:
            raise ValueError("Log ID must be a positive integer.")

        return self.audit_log_repository.get_log_by_id(log_id)

    def get_logs_by_user(self, user_id, user):
        self.authorize_audit_log_access(user)

        if not isinstance(user_id, int) or user_id <= 0:
            raise ValueError("User ID must be a positive integer.")

        return self.audit_log_repository.get_logs_by_user(user_id)

    def get_logs_by_action(self, action, user):
        self.authorize_audit_log_access(user)

        if not isinstance(action, str) or not action.strip():
            raise ValueError("Action must be a non-empty string.")

        return self.audit_log_repository.get_logs_by_action(action.strip())

    def get_logs_by_date_range(self, start_date, end_date, user):
        self.authorize_audit_log_access(user)

        if start_date > end_date:
            raise ValueError("Start date cannot be after end date.")

        return self.audit_log_repository.get_logs_by_date_range(
            start_date, end_date
        )
