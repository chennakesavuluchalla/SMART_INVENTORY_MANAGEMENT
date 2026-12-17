
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from services.category_service import CategoryService

service = CategoryService()

print("Category Service initialized successfully!")
