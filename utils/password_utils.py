
import hashlib
import hmac
import os


ITERATIONS = 600000


def hash_password(password):

    if not isinstance(password, str) or not password:
        raise ValueError("Password must be a non-empty string.")

    salt = os.urandom(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        ITERATIONS
    )

    return salt.hex() + ":" + password_hash.hex()


def verify_password(password, stored_password):

    if not isinstance(password, str):
        return False

    if not isinstance(stored_password, str):
        return False

    try:
        salt_hex, hash_hex = stored_password.split(":")

        salt = bytes.fromhex(salt_hex)
        expected_hash = bytes.fromhex(hash_hex)

        if len(salt) != 16 or len(expected_hash) != 32:
            return False

        new_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            salt,
            ITERATIONS
        )

        return hmac.compare_digest(new_hash, expected_hash)

    except (ValueError, TypeError):
        return False
