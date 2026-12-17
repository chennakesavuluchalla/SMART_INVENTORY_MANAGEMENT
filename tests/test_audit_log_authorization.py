
from services.audit_log_service import AuditLogService


def test_audit_log_role_authorization():

    service = AuditLogService()

    admin = service.user_repository.get_by_id(1)
    manager = service.user_repository.get_by_id(4)
    employee = service.user_repository.get_by_id(3)

    service.authorize_audit_log_access(admin)
    print("ADMIN audit log access authorized.")

    service.authorize_audit_log_access(manager)
    print("MANAGER audit log access authorized.")

    try:
        service.authorize_audit_log_access(employee)

    except PermissionError:
        print("EMPLOYEE audit log access denied correctly.")

    else:
        raise AssertionError(
            "EMPLOYEE should not access audit logs."
        )


def test_audit_log_data_access():

    service = AuditLogService()

    admin = service.user_repository.get_by_id(1)
    manager = service.user_repository.get_by_id(4)
    employee = service.user_repository.get_by_id(3)

    admin_logs = service.get_all_logs(admin)
    print("ADMIN can retrieve audit logs.")

    manager_logs = service.get_all_logs(manager)
    print("MANAGER can retrieve audit logs.")

    try:
        service.get_all_logs(employee)

    except PermissionError:
        print("EMPLOYEE cannot retrieve audit logs.")

    else:
        raise AssertionError(
            "EMPLOYEE bypassed audit log authorization."
        )


if __name__ == "__main__":

    test_audit_log_role_authorization()
    test_audit_log_data_access()

    print("\nAll audit log authorization tests passed.")
