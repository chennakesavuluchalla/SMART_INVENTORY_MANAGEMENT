
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from repositories.category_repository import CategoryRepository

repository = CategoryRepository()

category = repository.get_by_id(1)

if category:
    print(category.get_category_details())
else:
    print("Category not found.")
