"""One entry point for all test data. Tests only talk to this class."""
from data_sources.excel_reader import ExcelReader
from data_sources.database_reader import DatabaseReader
from data_sources.redis_reader import RedisReader


class DataManager:
    def __init__(self):
        self.excel = ExcelReader()
        self.database = DatabaseReader()
        self.redis = RedisReader()

    def get_user(self, user_key):            # Excel
        return self.excel.get_row("users", user_key)

    def get_product_name(self, product_key):  # Database
        return self.database.get_product_name(product_key)

    def get_checkout_data(self, data_key):    # Redis
        return self.redis.get_hash(f"checkout:{data_key}")
