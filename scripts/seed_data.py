"""Creates Excel + SQLite files and loads data into LIVE Redis.
Run once before the tests:  python scripts/seed_data.py
"""
import sqlite3
import sys
from pathlib import Path

import redis
from openpyxl import Workbook

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from config.settings import DB_FILE, EXCEL_FILE, REDIS_HOST, REDIS_PORT  # noqa: E402

Path(EXCEL_FILE).parent.mkdir(exist_ok=True)

# 1) Excel -> users
wb = Workbook()
ws = wb.active
ws.title = "users"
ws.append(["user_key", "username", "password"])
ws.append(["standard_user", "standard_user", "secret_sauce"])
ws.append(["locked_user", "locked_out_user", "secret_sauce"])
ws.append(["invalid_user", "wrong_user", "wrong_pass"])
wb.save(EXCEL_FILE)
print(f"Excel written : {EXCEL_FILE}")

# 2) SQLite -> products
Path(DB_FILE).unlink(missing_ok=True)
with sqlite3.connect(DB_FILE) as conn:
    conn.execute("CREATE TABLE products (key TEXT PRIMARY KEY, name TEXT)")
    conn.executemany(
        "INSERT INTO products VALUES (?, ?)",
        [("backpack", "Sauce Labs Backpack"),
         ("bike_light", "Sauce Labs Bike Light"),
         ("onesie", "Sauce Labs Onesie")],
    )
print(f"Database written: {DB_FILE}")

# 3) Redis (live server) -> checkout data
try:
    r = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, decode_responses=True)
    r.ping()
except redis.exceptions.ConnectionError:
    sys.exit(f"ERROR: Redis is not running on {REDIS_HOST}:{REDIS_PORT}. "
             "Start it with: docker compose up -d")

checkout = {
    "checkout:valid":         {"first_name": "Ali",  "last_name": "Khan", "postal_code": "38000"},
    "checkout:missing_first": {"first_name": "",     "last_name": "Khan", "postal_code": "38000"},
    "checkout:missing_last":  {"first_name": "Ali",  "last_name": "",     "postal_code": "38000"},
    "checkout:missing_zip":   {"first_name": "Ali",  "last_name": "Khan", "postal_code": ""},
}
for key, values in checkout.items():
    r.delete(key)
    r.hset(key, mapping=values)
print(f"Redis loaded  : {len(checkout)} keys on {REDIS_HOST}:{REDIS_PORT}")
