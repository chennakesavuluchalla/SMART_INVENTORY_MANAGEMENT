
from repositories.user_repository import UserRepository
from utils.password_utils import verify_password
from datetime import datetime


class AuthService:

    MAX_FAILED_ATTEMPTS = 5

    def __init__(self):
        self.user_repository = UserRepository()

    def login(self, username, password):

        # Step 1: Validate input
        if (
            not isinstance(username, str)
            or not username.strip()
            or not isinstance(password, str)
            or not password
        ):
            print("Login failed: Invalid username or password.")
            return None

        username = username.strip()

        try:
            # Step 2: Find user
            user = self.user_repository.get_by_username(username)

            if user is None:
                print("Login failed: User not found.")
                return None

            # Step 3: Check account status
            if not user.is_account_active():
                print("Login failed: Account is inactive.")
                return None

            # Step 4: Check account lock
            locked_until = self.user_repository.get_locked_until(
                username
            )

            if locked_until is not None:

                if locked_until > datetime.now():
                    remaining_time = locked_until - datetime.now()

                    remaining_minutes = (
                        int(remaining_time.total_seconds() // 60) + 1
                    )

                    print(
                        "Login failed: Account is temporarily locked. "
                        f"Try again in approximately {remaining_minutes} minutes."
                    )
                    return None

                # Expired lock
                self.user_repository.reset_failed_attempts(username)

            # Step 5: Check failed attempts
            failed_attempts = (
                self.user_repository.get_failed_attempts(username)
            )

            if failed_attempts is None:
                print("Login failed: Unable to check account security.")
                return None

            if failed_attempts >= self.MAX_FAILED_ATTEMPTS:
                print("Login failed: Account locked due to too many failed attempts.")
                return None

            # Step 6: Retrieve password hash
            stored_hash = self.user_repository.get_password_hash(
                username
            )

            if stored_hash is None:
                print("Login failed: Unable to verify credentials.")
                return None

            # Step 7: Verify password
            if not verify_password(password, stored_hash):

                self.user_repository.increment_failed_attempts(
                    username
                )

                failed_attempts += 1

                if failed_attempts >= self.MAX_FAILED_ATTEMPTS:

                    self.user_repository.lock_account(username)

                    print("Login failed: Account locked for 15 minutes.")

                else:
                    remaining_attempts = (
                        self.MAX_FAILED_ATTEMPTS - failed_attempts
                    )

                    print(
                        "Login failed: Incorrect password. "
                        f"{remaining_attempts} attempts remaining."
                    )

                return None

            # Step 8: Reset failed attempts
            self.user_repository.reset_failed_attempts(username)

            # Step 9: Login successful
            print("Login successful!")
            return user

        except RuntimeError as error:
            print(f"Login failed: Account security check unavailable. {error}")
            return None
