"""Reads test data from a SQLite database."""
import sqlite3
from config.settings import DB_FILE


class DatabaseReader:
    def __init__(self, db_path=DB_FILE):
        self.db_path = db_path

    def get_product_name(self, product_key):
        with sqlite3.connect(self.db_path) as conn:
            row = conn.execute(
                "SELECT name FROM products WHERE key = ?", (product_key,)
            ).fetchone()
        if row is None:
            raise KeyError(f"Product '{product_key}' not found in database")
        return row[0]
