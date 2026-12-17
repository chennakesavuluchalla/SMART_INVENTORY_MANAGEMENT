import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from repositories.user_repository import UserRepository

repository = UserRepository()

user = repository.get_by_username("kesav")

print(user)
