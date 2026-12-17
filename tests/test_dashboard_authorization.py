
from services.dashboard_service import DashboardService


def test_dashboard_role_authorization():
    service = DashboardService()

    admin = service.user_repository.get_by_id(1)
    manager = service.user_repository.get_by_id(4)
    employee = service.user_repository.get_by_id(3)

    service.authorize_dashboard_access(admin)
    print("ADMIN dashboard access authorized.")

    service.authorize_dashboard_access(manager)
    print("MANAGER dashboard access authorized.")

    try:
        service.authorize_dashboard_access(employee)
    except PermissionError:
        print("EMPLOYEE dashboard access denied correctly.")
    else:
        raise AssertionError("EMPLOYEE should not access dashboard.")


def test_dashboard_data_access():
    service = DashboardService()

    admin = service.user_repository.get_by_id(1)
    manager = service.user_repository.get_by_id(4)
    employee = service.user_repository.get_by_id(3)

    # Test ADMIN dashboard data access
    result = service.get_total_active_products(admin)
    assert result is not None
    print("ADMIN can retrieve dashboard data.")

    # Test MANAGER dashboard data access
    result = service.get_total_active_products(manager)
    assert result is not None
    print("MANAGER can retrieve dashboard data.")

    # Test EMPLOYEE dashboard data access
    try:
        service.get_total_active_products(employee)
    except PermissionError:
        print("EMPLOYEE cannot retrieve dashboard data.")
    else:
        raise AssertionError("EMPLOYEE bypassed dashboard authorization.")


if __name__ == "__main__":
    test_dashboard_role_authorization()
    test_dashboard_data_access()
