
from services.inventory_adjustment_service import (
    InventoryAdjustmentService
)


def test_authorize_user_roles():
    service = InventoryAdjustmentService()

    admin = service.validate_user(1)
    assert admin.role == "ADMIN"

    manager = service.validate_user(4)
    assert manager.role == "MANAGER"

    try:
        service.validate_user(3)
    except PermissionError:
        pass
    else:
        raise AssertionError("EMPLOYEE should not be authorized.")

    print("Role authorization tests passed.")


def test_read_access_authorization():
    service = InventoryAdjustmentService()

    employee = service.user_repository.get_by_id(3)

    try:
        service.get_all_adjustments(employee)
    except PermissionError:
        print("Employee denied access to all adjustments.")
    else:
        raise AssertionError("Employee accessed all adjustments.")

    try:
        service.get_adjustment_by_id(1, employee)
    except PermissionError:
        print("Employee denied access to adjustment details.")
    else:
        raise AssertionError("Employee accessed adjustment details.")

    manager = service.user_repository.get_by_id(4)
    adjustments = service.get_all_adjustments(manager)

    assert adjustments is not None
    print("Manager read access test passed.")


def test_admin_read_access():
    service = InventoryAdjustmentService()

    admin = service.user_repository.get_by_id(1)

    adjustments = service.get_all_adjustments(admin)
    assert adjustments is not None
    print("Admin can view all adjustments.")

    adjustment = service.get_adjustment_by_id(1, admin)
    assert adjustment is not None
    print("Admin can view individual adjustment details.")


if __name__ == "__main__":
    test_authorize_user_roles()
    test_read_access_authorization()
    test_admin_read_access()
