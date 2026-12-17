
import sys
from pathlib import Path
from unittest.mock import patch
from datetime import datetime, timedelta

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from services.auth_service import AuthService


def create_mock_user(
    user_id=1,
    username="test_user",
    is_active=True
):
    from unittest.mock import MagicMock

    user = MagicMock()
    user.user_id = user_id
    user.username = username
    user.is_active = is_active

    user.is_account_active.return_value = is_active

    return user


# TEST 1: Successful login

def test_successful_login():
    user = create_mock_user()

    with patch("services.auth_service.UserRepository") as MockRepository:

        repository = MockRepository.return_value

        repository.get_by_username.return_value = user
        repository.get_locked_until.return_value = None
        repository.get_failed_attempts.return_value = 0
        repository.get_password_hash.return_value = "valid_hash"

        with patch(
            "services.auth_service.verify_password",
            return_value=True
        ):
            auth = AuthService()
            result = auth.login("test_user", "correct_password")

        assert result == user

        repository.reset_failed_attempts.assert_called_once_with(
            "test_user"
        )

    print("PASS: Successful login")


# TEST 2: Incorrect password

def test_incorrect_password():
    user = create_mock_user()

    with patch("services.auth_service.UserRepository") as MockRepository:

        repository = MockRepository.return_value

        repository.get_by_username.return_value = user
        repository.get_locked_until.return_value = None
        repository.get_failed_attempts.return_value = 0
        repository.get_password_hash.return_value = "valid_hash"

        with patch(
            "services.auth_service.verify_password",
            return_value=False
        ):
            auth = AuthService()
            result = auth.login("test_user", "wrong_password")

        assert result is None

        repository.increment_failed_attempts.assert_called_once_with(
            "test_user"
        )

    print("PASS: Incorrect password")


# TEST 3: Inactive account

def test_inactive_account():
    user = create_mock_user(is_active=False)

    with patch("services.auth_service.UserRepository") as MockRepository:

        repository = MockRepository.return_value
        repository.get_by_username.return_value = user

        auth = AuthService()
        result = auth.login("test_user", "password")

        assert result is None

        repository.get_password_hash.assert_not_called()

    print("PASS: Inactive account denied")


# TEST 4: Unknown username

def test_unknown_username():
    with patch("services.auth_service.UserRepository") as MockRepository:

        repository = MockRepository.return_value
        repository.get_by_username.return_value = None

        auth = AuthService()
        result = auth.login("unknown_user", "password")

        assert result is None

    print("PASS: Unknown username denied")


# TEST 5: Account currently locked

def test_locked_account():
    user = create_mock_user()

    with patch("services.auth_service.UserRepository") as MockRepository:

        repository = MockRepository.return_value

        repository.get_by_username.return_value = user
        repository.get_locked_until.return_value = (
            datetime.now() + timedelta(minutes=10)
        )

        auth = AuthService()
        result = auth.login("test_user", "password")

        assert result is None

        repository.get_password_hash.assert_not_called()

    print("PASS: Locked account denied")


# TEST 6: Database failure

def test_database_failure():
    with patch("services.auth_service.UserRepository") as MockRepository:

        repository = MockRepository.return_value

        repository.get_by_username.side_effect = RuntimeError(
            "Database unavailable"
        )

        auth = AuthService()
        result = auth.login("test_user", "password")

        assert result is None

    print("PASS: Database failure handled")


# TEST 7: Fifth incorrect attempt locks account

def test_fifth_failed_attempt_locks_account():
    user = create_mock_user()

    with patch("services.auth_service.UserRepository") as MockRepository:

        repository = MockRepository.return_value

        repository.get_by_username.return_value = user
        repository.get_locked_until.return_value = None
        repository.get_failed_attempts.return_value = 4
        repository.get_password_hash.return_value = "valid_hash"

        with patch(
            "services.auth_service.verify_password",
            return_value=False
        ):
            auth = AuthService()
            result = auth.login("test_user", "wrong_password")

        assert result is None

        repository.increment_failed_attempts.assert_called_once_with(
            "test_user"
        )

        repository.lock_account.assert_called_once_with(
            "test_user"
        )

    print("PASS: Fifth failed attempt locks account")


# TEST 8: Expired account lock resets attempts

def test_expired_lock_resets_attempts():
    user = create_mock_user()

    with patch("services.auth_service.UserRepository") as MockRepository:

        repository = MockRepository.return_value

        repository.get_by_username.return_value = user
        repository.get_locked_until.return_value = (
            datetime.now() - timedelta(minutes=1)
        )
        repository.get_failed_attempts.return_value = 0
        repository.get_password_hash.return_value = "valid_hash"

        with patch(
            "services.auth_service.verify_password",
            return_value=True
        ):
            auth = AuthService()
            result = auth.login("test_user", "correct_password")

        assert result == user

        assert repository.reset_failed_attempts.call_count == 2

    print("PASS: Expired lock resets attempts")


# TEST 9: Invalid login inputs

def test_invalid_login_inputs():
    with patch("services.auth_service.UserRepository") as MockRepository:

        auth = AuthService()

        invalid_inputs = [
            ("", "password"),
            ("test_user", ""),
            ("   ", "password"),
            (None, "password"),
            ("test_user", None),
            (123, "password")
        ]

        for username, password in invalid_inputs:
            result = auth.login(username, password)
            assert result is None

        MockRepository.return_value.get_by_username.assert_not_called()

    print("PASS: Invalid login inputs rejected")


# RUN ALL TESTS

def run_all_tests():

    print("\nAUTHENTICATION SECURITY TESTS")
    print("=" * 45)

    test_successful_login()
    test_incorrect_password()
    test_inactive_account()
    test_unknown_username()
    test_locked_account()
    test_database_failure()
    test_fifth_failed_attempt_locks_account()
    test_expired_lock_resets_attempts()
    test_invalid_login_inputs()

    print("=" * 45)
    print("All 9 authentication tests passed!")


if __name__ == "__main__":
    run_all_tests()
