
from utils.password_utils import hash_password, verify_password

# Test password
password = "Admin@123"

# Generate password hash
stored_hash = hash_password(password)

print("Generated password hash:")
print(stored_hash)

# Verify correct password
print("\nCorrect password test:")
print(verify_password("Admin@123", stored_hash))

# Verify incorrect password
print("\nIncorrect password test:")
print(verify_password("WrongPassword", stored_hash))
