"""All settings in ONE place. Override any of them with environment variables."""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Application under test
BASE_URL = os.getenv("BASE_URL", "https://www.saucedemo.com")

# Data sources
EXCEL_FILE = ROOT / "data" / "test_data.xlsx"
DB_FILE = ROOT / "data" / "test_data.db"
REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
REDIS_PORT = int(os.getenv("REDIS_PORT", "6379"))
