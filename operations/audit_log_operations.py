
from services.audit_log_service import AuditLogService


class AuditLogOperations:

    def __init__(self):
        self.audit_log_service = AuditLogService()

    def view_all_logs(self, user):

        print("\n========== ALL AUDIT LOGS ==========")

        try:
            logs = self.audit_log_service.get_all_logs(user)

            if not logs:
                print("No audit logs found.")
                return

            for log in logs:
                details = log.get_log_details()

                print("\n-----------------------------------")
                print(f"Log ID: {details['log_id']}")
                print(f"User ID: {details['user_id']}")
                print(f"Action: {details['action']}")
                print(f"Table: {details['table_name']}")
                print(f"Record ID: {details['record_id']}")
                print(f"Old Values: {details['old_values']}")
                print(f"New Values: {details['new_values']}")
                print(f"IP Address: {details['ip_address']}")
                print(f"Action Time: {details['action_time']}")

            print("\n====================================")

        except PermissionError as error:
            print(f"\nAccess denied: {error}")

    def view_log_by_id(self, user):

        print("\n========== SEARCH AUDIT LOG ==========")

        try:
            log_id = int(input("Enter Audit Log ID: "))

            log = self.audit_log_service.get_log_by_id(log_id, user)

            if log is None:
                print("Audit log not found.")
                return

            details = log.get_log_details()

            for key, value in details.items():
                print(f"{key}: {value}")

        except ValueError as error:
            print(f"Invalid input: {error}")

        except PermissionError as error:
            print(f"Access denied: {error}")

        print("======================================")

    def view_logs_by_user(self, user):

        print("\n========== AUDIT LOGS BY USER ==========")

        try:
            user_id = int(input("Enter User ID: "))

            logs = self.audit_log_service.get_logs_by_user(
                user_id, user
            )

            if not logs:
                print("No audit logs found for this user.")
                return

            for log in logs:
                details = log.get_log_details()

                print("\n-----------------------------------")
                print(f"Log ID: {details['log_id']}")
                print(f"User ID: {details['user_id']}")
                print(f"Action: {details['action']}")
                print(f"Table: {details['table_name']}")
                print(f"Record ID: {details['record_id']}")
                print(f"Action Time: {details['action_time']}")

        except ValueError as error:
            print(f"Invalid input: {error}")

        except PermissionError as error:
            print(f"Access denied: {error}")

        print("========================================")

    def view_logs_by_action(self, user):

        print("\n========== AUDIT LOGS BY ACTION ==========")

        action = input("Enter Action Name: ").strip()

        try:
            logs = self.audit_log_service.get_logs_by_action(
                action, user
            )

            if not logs:
                print("No audit logs found for this action.")
                return

            for log in logs:
                details = log.get_log_details()

                print("\n-----------------------------------")
                print(f"Log ID: {details['log_id']}")
                print(f"User ID: {details['user_id']}")
                print(f"Action: {details['action']}")
                print(f"Table: {details['table_name']}")
                print(f"Record ID: {details['record_id']}")
                print(f"Action Time: {details['action_time']}")

        except ValueError as error:
            print(f"Invalid input: {error}")

        except PermissionError as error:
            print(f"Access denied: {error}")

        print("==========================================")

    def view_logs_by_date_range(self, user):

        print("\n========== AUDIT LOGS BY DATE RANGE ==========")

        start_date = input("Enter Start Date (YYYY-MM-DD): ").strip()
        end_date = input("Enter End Date (YYYY-MM-DD): ").strip()

        try:
            from datetime import datetime

            start_date = datetime.strptime(
                start_date, "%Y-%m-%d"
            ).date()

            end_date = datetime.strptime(
                end_date, "%Y-%m-%d"
            ).date()

            logs = self.audit_log_service.get_logs_by_date_range(
                start_date,
                end_date,
                user
            )

            if not logs:
                print("No audit logs found in this date range.")
                return

            for log in logs:
                details = log.get_log_details()

                print("\n-----------------------------------")
                print(f"Log ID: {details['log_id']}")
                print(f"User ID: {details['user_id']}")
                print(f"Action: {details['action']}")
                print(f"Table: {details['table_name']}")
                print(f"Record ID: {details['record_id']}")
                print(f"Action Time: {details['action_time']}")

        except ValueError as error:
            print(f"Invalid input: {error}")

        except PermissionError as error:
            print(f"Access denied: {error}")

        print("==============================================")

    def audit_log_menu(self, user):

        while True:

            print("\n========== AUDIT LOG MANAGEMENT ==========")
            print("1. View All Audit Logs")
            print("2. Search Audit Log by ID")
            print("3. View Logs by User ID")
            print("4. View Logs by Action")
            print("5. View Logs by Date Range")
            print("0. Back to Main Menu")

            choice = input("Enter your choice: ").strip()

            if choice == "1":
                self.view_all_logs(user)

            elif choice == "2":
                self.view_log_by_id(user)

            elif choice == "3":
                self.view_logs_by_user(user)

            elif choice == "4":
                self.view_logs_by_action(user)

            elif choice == "5":
                self.view_logs_by_date_range(user)

            elif choice == "0":
                print("Returning to Main Menu...")
                break

            else:
                print("Invalid choice. Please try again.")
