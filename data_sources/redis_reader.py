"""Reads test data from a LIVE Redis server (no mocks)."""
import redis
from config.settings import REDIS_HOST, REDIS_PORT


class RedisReader:
    def __init__(self, host=REDIS_HOST, port=REDIS_PORT):
        self.client = redis.Redis(host=host, port=port, decode_responses=True)
        self.client.ping()  # fails immediately if Redis is not running

    def get_hash(self, key):
        data = self.client.hgetall(key)
        if not data:
            raise KeyError(f"Redis key '{key}' not found. Did you run seed_data.py?")
        return data
