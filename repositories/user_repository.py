
from db_connection import get_connection
from models.user import User
from mysql.connector import Error


class UserRepository:

    def __init__(self):
        pass

    def get_by_username(self, username):
        connection = get_connection()

        if connection is None:
            raise RuntimeError("Unable to connect to the database.")

        cursor = None

        try:
            cursor = connection.cursor(dictionary=True)

            cursor.execute(
                "SELECT * FROM users WHERE username = %s",
                (username,)
            )

            user_data = cursor.fetchone()

            if user_data is None:
                return None

            return User(
                user_id=user_data["user_id"],
                username=user_data["username"],
                full_name=user_data["full_name"],
                email=user_data["email"],
                role=user_data["role"],
                is_active=bool(user_data["is_active"])
            )

        except Error as error:
            raise RuntimeError(
                "Unable to retrieve user information."
            ) from error

        finally:
            if cursor is not None:
                cursor.close()
            connection.close()

    def get_by_id(self, user_id):
        connection = get_connection()

        if connection is None:
            raise RuntimeError("Unable to connect to the database.")

        cursor = None

        try:
            cursor = connection.cursor(dictionary=True)

            cursor.execute(
                """
                SELECT user_id, username, full_name, email, role, is_active
                FROM users
                WHERE user_id = %s
                """,
                (user_id,)
            )

            user_data = cursor.fetchone()

            if user_data is None:
                return None

            return User(
                user_id=user_data["user_id"],
                username=user_data["username"],
                full_name=user_data["full_name"],
                email=user_data["email"],
                role=user_data["role"],
                is_active=bool(user_data["is_active"])
            )

        except Error as error:
            raise RuntimeError(
                "Unable to retrieve user information."
            ) from error

        finally:
            if cursor is not None:
                cursor.close()
            connection.close()

    def get_password_hash(self, username):
        connection = get_connection()

        if connection is None:
            raise RuntimeError("Unable to connect to the database.")

        cursor = None

        try:
            cursor = connection.cursor()

            cursor.execute(
                "SELECT password_hash FROM users WHERE username = %s",
                (username,)
            )

            result = cursor.fetchone()

            if result is None:
                return None

            return result[0]

        except Error as error:
            raise RuntimeError(
                "Unable to retrieve password information."
            ) from error

        finally:
            if cursor is not None:
                cursor.close()
            connection.close()

    def increment_failed_attempts(self, username):
        connection = get_connection()

        if connection is None:
            raise RuntimeError("Unable to connect to the database.")

        cursor = None

        try:
            cursor = connection.cursor()

            cursor.execute(
                """
                UPDATE users
                SET failed_login_attempts = failed_login_attempts + 1
                WHERE username = %s
                """,
                (username,)
            )

            if cursor.rowcount != 1:
                raise RuntimeError("Unable to update login attempts.")

            connection.commit()
            return True

        except Error as error:
            connection.rollback()
            raise RuntimeError(
                "Unable to update failed login attempts."
            ) from error

        finally:
            if cursor is not None:
                cursor.close()
            connection.close()

    def reset_failed_attempts(self, username):
        connection = get_connection()

        if connection is None:
            raise RuntimeError("Unable to connect to the database.")

        cursor = None

        try:
            cursor = connection.cursor()

            cursor.execute(
                """
                UPDATE users
                SET failed_login_attempts = 0,
                    locked_until = NULL
                WHERE username = %s
                """,
                (username,)
            )

            # Check account existence instead of relying on rowcount.
            cursor.execute(
                "SELECT user_id FROM users WHERE username = %s",
                (username,)
            )

            if cursor.fetchone() is None:
                raise RuntimeError("User account not found.")

            connection.commit()
            return True

        except Error as error:
            connection.rollback()
            raise RuntimeError(
                "Unable to reset failed login attempts."
            ) from error

        finally:
            if cursor is not None:
                cursor.close()
            connection.close()

    def get_failed_attempts(self, username):
        connection = get_connection()

        if connection is None:
            raise RuntimeError("Unable to connect to the database.")

        cursor = None

        try:
            cursor = connection.cursor()

            cursor.execute(
                """
                SELECT failed_login_attempts
                FROM users
                WHERE username = %s
                """,
                (username,)
            )

            result = cursor.fetchone()

            if result is None:
                return None

            return result[0]

        except Error as error:
            raise RuntimeError(
                "Unable to retrieve failed login attempts."
            ) from error

        finally:
            if cursor is not None:
                cursor.close()
            connection.close()

    def get_locked_until(self, username):
        connection = get_connection()

        if connection is None:
            raise RuntimeError("Unable to connect to the database.")

        cursor = None

        try:
            cursor = connection.cursor()

            cursor.execute(
                """
                SELECT locked_until
                FROM users
                WHERE username = %s
                """,
                (username,)
            )

            result = cursor.fetchone()

            if result is None:
                return None

            return result[0]

        except Error as error:
            raise RuntimeError(
                "Unable to retrieve account lock information."
            ) from error

        finally:
            if cursor is not None:
                cursor.close()
            connection.close()

    def lock_account(self, username):
        connection = get_connection()

        if connection is None:
            raise RuntimeError("Unable to connect to the database.")

        cursor = None

        try:
            cursor = connection.cursor()

            cursor.execute(
                """
                UPDATE users
                SET locked_until = DATE_ADD(NOW(), INTERVAL 15 MINUTE)
                WHERE username = %s
                """,
                (username,)
            )

            if cursor.rowcount != 1:
                raise RuntimeError("Unable to lock user account.")

            connection.commit()
            return True

        except Error as error:
            connection.rollback()
            raise RuntimeError(
                "Unable to lock user account."
            ) from error

        finally:
            if cursor is not None:
                cursor.close()
            connection.close()
