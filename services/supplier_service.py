
from repositories.supplier_repository import SupplierRepository
from repositories.user_repository import UserRepository


class SupplierService:

    def __init__(self):
        self.supplier_repository = SupplierRepository()
        self.user_repository = UserRepository()

    # ---------------- AUTHORIZATION ----------------

    def authorize_supplier_access(self, user):

        if user is None or not hasattr(user, "user_id"):
            raise PermissionError("Authentication required.")

        active_user = self.user_repository.get_by_id(user.user_id)

        if active_user is None or not active_user.is_active:
            raise PermissionError("User account is inactive or invalid.")

        if not (active_user.is_admin() or active_user.is_manager()):
            raise PermissionError(
                "You do not have permission to manage suppliers."
            )

        return True

    # ---------------- VALIDATION ----------------

    def validate_supplier(self, supplier):

        if not supplier.supplier_name or not supplier.supplier_name.strip():
            raise ValueError("Supplier name cannot be empty.")

        if len(supplier.supplier_name) > 150:
            raise ValueError("Supplier name cannot exceed 150 characters.")

        if supplier.contact_person and len(supplier.contact_person) > 100:
            raise ValueError("Contact person cannot exceed 100 characters.")

        if supplier.phone and len(supplier.phone) > 20:
            raise ValueError("Phone number cannot exceed 20 characters.")

        if supplier.email and len(supplier.email) > 150:
            raise ValueError("Email cannot exceed 150 characters.")

        return True

    # ---------------- ADD SUPPLIER ----------------

    def add_supplier(self, supplier, user):

        self.authorize_supplier_access(user)
        self.validate_supplier(supplier)

        existing_suppliers = self.supplier_repository.get_all()

        for existing in existing_suppliers:
            if (
                existing.supplier_name.strip().lower()
                == supplier.supplier_name.strip().lower()
                and existing.is_supplier_active()
            ):
                raise ValueError("Supplier already exists.")

        supplier_id = self.supplier_repository.add_supplier(supplier)

        return supplier_id

    # ---------------- UPDATE SUPPLIER ----------------

    def update_supplier(self, supplier, user):

        self.authorize_supplier_access(user)
        self.validate_supplier(supplier)

        if not supplier.supplier_id:
            raise ValueError("Supplier ID is required.")

        existing = self.supplier_repository.get_by_id(
            supplier.supplier_id
        )

        if existing is None:
            raise ValueError("Supplier not found.")

        if not existing.is_supplier_active():
            raise ValueError("Cannot update an inactive supplier.")

        all_suppliers = self.supplier_repository.get_all()

        for item in all_suppliers:
            if (
                item.supplier_id != supplier.supplier_id
                and item.supplier_name.strip().lower()
                == supplier.supplier_name.strip().lower()
                and item.is_supplier_active()
            ):
                raise ValueError("Supplier name already exists.")

        return self.supplier_repository.update_supplier(supplier)

    # ---------------- DELETE SUPPLIER ----------------

    def delete_supplier(self, supplier_id, user):

        self.authorize_supplier_access(user)

        if not isinstance(supplier_id, int) or supplier_id <= 0:
            raise ValueError("Invalid supplier ID.")

        existing = self.supplier_repository.get_by_id(supplier_id)

        if existing is None:
            raise ValueError("Supplier not found.")

        if not existing.is_supplier_active():
            raise ValueError("Supplier is already inactive.")

        return self.supplier_repository.delete_supplier(supplier_id)

    # ---------------- SEARCH SUPPLIER ----------------

    def get_supplier(self, supplier_id, user):

        self.authorize_supplier_access(user)

        if not isinstance(supplier_id, int) or supplier_id <= 0:
            raise ValueError("Invalid supplier ID.")

        supplier = self.supplier_repository.get_by_id(supplier_id)

        if supplier is None:
            raise ValueError("Supplier not found.")

        return supplier

    # ---------------- VIEW ALL SUPPLIERS ----------------

    def get_all_suppliers(self, user):

        self.authorize_supplier_access(user)

        return self.supplier_repository.get_all()

    # ---------------- VIEW ACTIVE SUPPLIERS ----------------

    def get_active_suppliers(self, user):

        self.authorize_supplier_access(user)

        suppliers = self.supplier_repository.get_all()

        active_suppliers = []

        for supplier in suppliers:
            if supplier.is_supplier_active():
                active_suppliers.append(supplier)

        return active_suppliers
