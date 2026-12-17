import json

from db_connection import get_connection
from models.audit_log import AuditLog


class AuditLogRepository:

    def __init__(self):
        self.connection = get_connection()

    def get_all_logs(self):

        cursor = self.connection.cursor()

        try:

            query = """
                SELECT
                    log_id,
                    user_id,
                    action,
                    table_name,
                    record_id,
                    old_values,
                    new_values,
                    ip_address,
                    action_time
                FROM audit_logs
                ORDER BY action_time DESC
            """

            cursor.execute(query)

            rows = cursor.fetchall()

            audit_logs = []

            for row in rows:

                old_values = row[5]
                new_values = row[6]

                if isinstance(old_values, str):
                    old_values = json.loads(old_values)

                if isinstance(new_values, str):
                    new_values = json.loads(new_values)

                audit_log = AuditLog(
                    row[0],
                    row[1],
                    row[2],
                    row[3],
                    row[4],
                    old_values,
                    new_values,
                    row[7],
                    row[8]
                )

                audit_logs.append(audit_log)

            return audit_logs

        finally:
            cursor.close()

    def get_log_by_id(self, log_id):

        cursor = self.connection.cursor()

        try:

            query = """
                SELECT
                    log_id,
                    user_id,
                    action,
                    table_name,
                    record_id,
                    old_values,
                    new_values,
                    ip_address,
                    action_time
                FROM audit_logs
                WHERE log_id = %s
            """

            cursor.execute(query, (log_id,))

            row = cursor.fetchone()

            if row is None:
                return None

            old_values = row[5]
            new_values = row[6]

            if isinstance(old_values, str):
                old_values = json.loads(old_values)

            if isinstance(new_values, str):
                new_values = json.loads(new_values)

            return AuditLog(
                row[0],
                row[1],
                row[2],
                row[3],
                row[4],
                old_values,
                new_values,
                row[7],
                row[8]
            )

        finally:
            cursor.close()

    def get_logs_by_user(self, user_id):

        cursor = self.connection.cursor()

        try:

            query = """
                SELECT
                    log_id,
                    user_id,
                    action,
                    table_name,
                    record_id,
                    old_values,
                    new_values,
                    ip_address,
                    action_time
                FROM audit_logs
                WHERE user_id = %s
                ORDER BY action_time DESC
            """

            cursor.execute(query, (user_id,))

            rows = cursor.fetchall()

            audit_logs = []

            for row in rows:

                old_values = row[5]
                new_values = row[6]

                if isinstance(old_values, str):
                    old_values = json.loads(old_values)

                if isinstance(new_values, str):
                    new_values = json.loads(new_values)

                audit_log = AuditLog(
                    row[0],
                    row[1],
                    row[2],
                    row[3],
                    row[4],
                    old_values,
                    new_values,
                    row[7],
                    row[8]
                )

                audit_logs.append(audit_log)

            return audit_logs

        finally:
            cursor.close()


    def get_logs_by_action(self, action):

        cursor = self.connection.cursor()

        try:

            query = """
                SELECT
                    log_id,
                    user_id,
                    action,
                    table_name,
                    record_id,
                    old_values,
                    new_values,
                    ip_address,
                    action_time
                FROM audit_logs
                WHERE action = %s
                ORDER BY action_time DESC
            """

            cursor.execute(query, (action,))

            rows = cursor.fetchall()

            audit_logs = []

            for row in rows:

                old_values = row[5]
                new_values = row[6]

                if isinstance(old_values, str):
                    old_values = json.loads(old_values)

                if isinstance(new_values, str):
                    new_values = json.loads(new_values)

                audit_log = AuditLog(
                    row[0],
                    row[1],
                    row[2],
                    row[3],
                    row[4],
                    old_values,
                    new_values,
                    row[7],
                    row[8]
                )

                audit_logs.append(audit_log)

            return audit_logs

        finally:
            cursor.close()


    def get_logs_by_date_range(self, start_date, end_date):

        cursor = self.connection.cursor()

        try:

            query = """
                SELECT
                    log_id,
                    user_id,
                    action,
                    table_name,
                    record_id,
                    old_values,
                    new_values,
                    ip_address,
                    action_time
                FROM audit_logs
                WHERE DATE(action_time) BETWEEN %s AND %s
                ORDER BY action_time DESC
            """

            cursor.execute(query, (start_date, end_date))

            rows = cursor.fetchall()

            audit_logs = []

            for row in rows:

                old_values = row[5]
                new_values = row[6]

                if isinstance(old_values, str):
                    old_values = json.loads(old_values)

                if isinstance(new_values, str):
                    new_values = json.loads(new_values)

                audit_log = AuditLog(
                    row[0],
                    row[1],
                    row[2],
                    row[3],
                    row[4],
                    old_values,
                    new_values,
                    row[7],
                    row[8]
                )

                audit_logs.append(audit_log)

            return audit_logs

        finally:
            cursor.close()
