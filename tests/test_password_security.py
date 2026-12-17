
from utils.password_utils import hash_password, verify_password


def test_password_security():

    password = "TestPassword123!"

    stored_hash = hash_password(password)

    assert ":" in stored_hash
    print("Password hashing successful.")

    assert verify_password(password, stored_hash)
    print("Correct password verified.")

    assert not verify_password("WrongPassword123!", stored_hash)
    print("Incorrect password rejected.")

    assert not verify_password("", stored_hash)
    print("Empty password rejected.")

    assert not verify_password(password, "invalid_hash")
    print("Invalid stored hash rejected.")

    second_hash = hash_password(password)

    assert stored_hash != second_hash
    print("Random salt generation verified.")

    assert verify_password(password, second_hash)
    print("Second password hash verified.")

    print("\nAll password security tests passed.")


if __name__ == "__main__":
    test_password_security()
