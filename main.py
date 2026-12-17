

from operations.category_operations import CategoryOperations
from operations.product_operations import ProductOperations
from operations.supplier_operations import SupplierOperations
from operations.purchase_operations import PurchaseOperations
from services.auth_service import AuthService
import getpass

from operations.customer_operations import CustomerOperations
from operations.sale_operations import SaleOperations
from operations.invoice_operations import InvoiceOperations
from operations.sales_return_operations import SalesReturnOperations
from operations.purchase_report_operations import PurchaseReportOperations
from operations.inventory_adjustment_operations import (
    InventoryAdjustmentOperations
)
from operations.sales_report_operations import SalesReportOperations
from operations.inventory_report_operations import InventoryReportOperations
from operations.dashboard_operations import DashboardOperations
from operations.audit_log_operations import AuditLogOperations


# ================= INITIALIZE OPERATIONS =================

category_operations = CategoryOperations()
product_operations = ProductOperations()
supplier_operations = SupplierOperations()
purchase_operations = PurchaseOperations()
customer_operations = CustomerOperations()
sale_operations = SaleOperations()
auth_service = AuthService()
invoice_operations = InvoiceOperations()
sales_return_operations = SalesReturnOperations()
adjustment_operations = InventoryAdjustmentOperations()
sales_report_operations = SalesReportOperations()
purchase_report_operations = PurchaseReportOperations()
inventory_report_operations = InventoryReportOperations()
dashboard_operations = DashboardOperations()
audit_log_operations = AuditLogOperations()


# ================= LOGIN =================

def login_user():

    print("\n========== USER LOGIN ==========")

    username = input("Enter username: ")
    password = getpass.getpass("Enter password: ")

    user = auth_service.login(username, password)

    if user is not None:
        print("\nWelcome,", user.get_display_name())
        print("Role:", user.role)
        return user

    return None


# ================= CUSTOMER MENU =================

def customer_menu(user):

    while True:

        print("\n========== CUSTOMER MANAGEMENT ==========")
        print("1. Add Customer")
        print("2. View All Customers")
        print("3. Search Customer")
        print("4. Update Customer")
        print("5. Deactivate Customer")
        print("6. View Active Customers")
        print("0. Back to Main Menu")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            customer_operations.add_customer(user)

        elif choice == "2":
            customer_operations.view_all_customers(user)

        elif choice == "3":
            customer_operations.search_customer(user)

        elif choice == "4":
            customer_operations.update_customer(user)

        elif choice == "5":
            customer_operations.deactivate_customer(user)

        elif choice == "6":
            customer_operations.view_active_customers(user)

        elif choice == "0":
            break

        else:
            print("\nInvalid choice. Please try again.")


# ================= SALES MENU =================

def sale_menu(user):

    while True:

        print("\n========== SALES MANAGEMENT ==========")
        print("1. Create Sale")

        if user.is_admin() or user.is_manager():
            print("2. View All Sales")
            print("3. Search Sale")
            print("4. View Sales by Customer")
            print("5. View Sales by Status")

        print("0. Back to Main Menu")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            sale_operations.create_sale(user)

        elif choice == "2":

            if user.is_admin() or user.is_manager():
                sale_operations.view_all_sales(user)
            else:
                print("\nAccess denied. You do not have permission.")

        elif choice == "3":

            if user.is_admin() or user.is_manager():
                sale_operations.search_sale(user)
            else:
                print("\nAccess denied. You do not have permission.")

        elif choice == "4":

            if user.is_admin() or user.is_manager():
                sale_operations.view_sales_by_customer(user)
            else:
                print("\nAccess denied. You do not have permission.")

        elif choice == "5":

            if user.is_admin() or user.is_manager():
                sale_operations.view_sales_by_status(user)
            else:
                print("\nAccess denied. You do not have permission.")

        elif choice == "0":
            break

        else:
            print("\nInvalid choice. Please try again.")


# ================= INVOICE MENU =================

def invoice_menu(user):

    while True:

        print("\n========== INVOICE MANAGEMENT ==========")
        print("1. View Sales Invoice")
        print("2. Generate PDF Invoice")
        print("0. Back to Main Menu")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":

            invoice_operations.generate_invoice(
                user,
                generate_pdf=False
            )

        elif choice == "2":

            invoice_operations.generate_invoice(
                user,
                generate_pdf=True
            )

        elif choice == "0":

            print("\nReturning to Main Menu...")
            break

        else:

            print("\nInvalid choice. Please try again.")


# ================= SALES RETURN MENU =================

def sales_return_menu(user):

    while True:

        print("\n========== SALES RETURN MANAGEMENT ==========")
        print("1. Process Sales Return")
        print("2. View All Sales Returns")
        print("3. Search Sales Return")
        print("0. Back")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            sales_return_operations.process_sales_return(user)

        elif choice == "2":
            sales_return_operations.view_all_returns(user)

        elif choice == "3":
            sales_return_operations.search_sales_return(user)

        elif choice == "0":
            break

        else:
            print("\nInvalid choice. Please try again.")


# ================= INVENTORY ADJUSTMENT MENU =================

def inventory_adjustment_menu(user):

    adjustment_operations.inventory_adjustment_menu(user)


# ================= REPORT MENUS =================

def sales_report_menu(user):

    if user.is_admin() or user.is_manager():
        sales_report_operations.sales_report_menu()
    else:
        print("\nAccess denied. You do not have permission.")


def purchase_report_menu(user):

    if user.is_admin() or user.is_manager():
        purchase_report_operations.purchase_report_menu()
    else:
        print("\nAccess denied. You do not have permission.")


def inventory_report_menu(user):

    if user.is_admin() or user.is_manager():
        inventory_report_operations.inventory_reports_menu()
    else:
        print("\nAccess denied. You do not have permission.")


def dashboard_menu(user):

    if user.is_admin() or user.is_manager():
        dashboard_operations.dashboard_menu(user)
    else:
        print("\nAccess denied. You do not have permission.")


def audit_log_menu(user):

    if user.is_admin() or user.is_manager():
        audit_log_operations.audit_log_menu(user)
    else:
        print("\nAccess denied. You do not have permission.")


# ================= PURCHASE MENU =================

def purchase_menu(user):

    while True:

        print("\n========== PURCHASE MANAGEMENT ==========")
        print("1. Create Purchase")
        print("2. View All Purchases")
        print("3. Search Purchase")
        print("4. View Purchases by Supplier")
        print("5. View Purchases by Status")
        print("6. Cancel Purchase")
        print("0. Back to Main Menu")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            purchase_operations.create_purchase(user)

        elif choice == "2":
            purchase_operations.view_all_purchases(user)

        elif choice == "3":
            purchase_operations.search_purchase(user)

        elif choice == "4":
            purchase_operations.view_purchases_by_supplier(user)

        elif choice == "5":
            purchase_operations.view_purchases_by_status(user)

        elif choice == "6":
            purchase_operations.cancel_purchase(user)

        elif choice == "0":

            print("\nReturning to Main Menu...")
            break

        else:

            print("\nInvalid choice. Please try again.")


# ================= PRODUCT MENU =================

def product_menu(user):

    while True:

        print("\n========== PRODUCT MANAGEMENT ==========")
        print("1. Add Product")
        print("2. View All Products")
        print("3. Search Product")
        print("4. Update Product")
        print("5. Deactivate Product")
        print("6. View Low Stock Products")
        print("7. View Active Products")
        print("0. Back to Main Menu")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            product_operations.add_product(user)

        elif choice == "2":
            product_operations.view_all_products(user)

        elif choice == "3":
            product_operations.search_product(user)

        elif choice == "4":
            product_operations.update_product(user)

        elif choice == "5":
            product_operations.delete_product(user)

        elif choice == "6":
            product_operations.view_low_stock_products(user)

        elif choice == "7":
            product_operations.view_active_products(user)

        elif choice == "0":
            break

        else:
            print("\nInvalid choice. Please try again.")


# ================= CATEGORY MENU =================

def category_menu(user):

    while True:

        print("\n========== CATEGORY MANAGEMENT ==========")
        print("1. Add Category")
        print("2. View All Categories")
        print("3. Search Category")
        print("4. Update Category")
        print("5. Deactivate Category")
        print("6. View Active Categories")
        print("7. Reactivate Category")
        print("0. Back to Main Menu")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            category_operations.add_category(user)

        elif choice == "2":
            category_operations.view_all_categories(user)

        elif choice == "3":
            category_operations.search_category(user)

        elif choice == "4":
            category_operations.update_category(user)

        elif choice == "5":
            category_operations.delete_category(user)

        elif choice == "6":
            category_operations.view_active_categories(user)

        elif choice == "7":
            category_operations.reactivate_category(user)

        elif choice == "0":
            break

        else:
            print("\nInvalid choice. Please try again.")


# ================= SUPPLIER MENU =================

def supplier_menu(user):

    while True:

        print("\n========== SUPPLIER MANAGEMENT ==========")
        print("1. Add Supplier")
        print("2. View All Suppliers")
        print("3. Search Supplier")
        print("4. Update Supplier")
        print("5. Deactivate Supplier")
        print("6. View Active Suppliers")
        print("0. Back to Main Menu")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            supplier_operations.add_supplier(user)

        elif choice == "2":
            supplier_operations.view_all_suppliers(user)

        elif choice == "3":
            supplier_operations.search_supplier(user)

        elif choice == "4":
            supplier_operations.update_supplier(user)

        elif choice == "5":
            supplier_operations.delete_supplier(user)

        elif choice == "6":
            supplier_operations.view_active_suppliers(user)

        elif choice == "0":
            break

        else:
            print("\nInvalid choice. Please try again.")


# ================= MAIN MENU =================

def main_menu(user):

    while True:

        print("\n========== SMART INVENTORY MANAGEMENT SYSTEM ==========")

        if user.is_admin() or user.is_manager():

            print("1. Purchase Management")
            print("2. Customer Management")
            print("3. Sales Management")
            print("4. Invoice Management")
            print("5. Sales Return Management")
            print("6. Inventory Adjustment Management")
            print("7. Sales Reports & Analytics")
            print("8. Purchase Reports & Analytics")
            print("9. Inventory Reports")
            print("10. Business Dashboard")
            print("11. Audit Log Management")
            print("12. Product Management")
            print("13. Category Management")
            print("14. Supplier Management")

        elif user.is_employee():

            print("3. Sales Management")

        print("0. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "0":

            print(
                "\nThank you for using "
                "Smart Inventory Management System!"
            )
            break

        elif choice == "1":

            if user.is_admin() or user.is_manager():
                purchase_menu(user)
            else:
                print("\nAccess denied!")

        elif choice == "2":

            if user.is_admin() or user.is_manager():
                customer_menu(user)
            else:
                print("\nAccess denied!")

        elif choice == "3":

            if (
                user.is_admin()
                or user.is_manager()
                or user.is_employee()
            ):
                sale_menu(user)
            else:
                print("\nAccess denied!")

        elif choice == "4":

            if user.is_admin() or user.is_manager():
                invoice_menu(user)
            else:
                print("\nAccess denied!")

        elif choice == "5":

            if user.is_admin() or user.is_manager():
                sales_return_menu(user)
            else:
                print("\nAccess denied. You do not have permission.")

        elif choice == "6":

            if user.is_admin() or user.is_manager():
                inventory_adjustment_menu(user)
            else:
                print("\nAccess denied. You do not have permission.")

        elif choice == "7":

            sales_report_menu(user)

        elif choice == "8":

            purchase_report_menu(user)

        elif choice == "9":

            inventory_report_menu(user)

        elif choice == "10":

            dashboard_menu(user)

        elif choice == "11":

            audit_log_menu(user)

        elif choice == "12":

            if user.is_admin() or user.is_manager():
                product_menu(user)
            else:
                print("\nAccess denied. You do not have permission.")

        elif choice == "13":

            if user.is_admin() or user.is_manager():
                category_menu(user)
            else:
                print("\nAccess denied. You do not have permission.")

        elif choice == "14":

            if user.is_admin() or user.is_manager():
                supplier_menu(user)
            else:
                print("\nAccess denied. You do not have permission.")

        else:

            print("\nInvalid choice. Please try again.")


# ================= APPLICATION ENTRY POINT =================

if __name__ == "__main__":

    logged_in_user = login_user()

    if logged_in_user is not None:
        main_menu(logged_in_user)

    else:
        print("\nUnable to login. Program terminated.")
