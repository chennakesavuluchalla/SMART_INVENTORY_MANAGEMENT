
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from models.user import User

user = User(
    user_id=1,
    username="kesav",
    full_name="System Administrator",
    email="kesav@example.com",
    role="ADMIN",
    is_active=True
)

print("User ID:", user.user_id)
print("Username:", user.username)
print("Full Name:", user.full_name)
print("Email:", user.email)
print("Role:", user.role)
print("Active:", user.is_active)

print("Account Status:", user.is_account_active())
print("Is Admin:", user.is_admin())
print("Is Manager:", user.is_manager())
print("Is Employee:", user.is_employee())
print("Display Name:", user.get_display_name())


