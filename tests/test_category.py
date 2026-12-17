
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from models.category import Category

category = Category(
    1,
    "Electronics",
    "Electronic devices and accessories",
    1
)

print(category.get_category_details())
print("Category Active:", category.is_category_active())
