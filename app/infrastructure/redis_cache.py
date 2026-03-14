import json
import redis


class RedisCache:
    def __init__(self, host="localhost", port=6379, db=0, ttl=60):
        self.ttl = ttl
        self.client = redis.Redis(host=host, port=port, db=db, decode_responses=True)

    def get_cache(self, key: str):
        data = self.client.get(key)
        if data is None:
            return None
        try:
            return json.loads(data)
        except json.JSONDecodeError:
            return None

    def set_cache(self, key: str, value: dict):
        payload = json.dumps(value)
        self.client.setex(key, self.ttl, payload)

    def delete_cache(self, key: str):
        self.client.delete(key)


def get_redis_cache():
    return RedisCache(host="localhost", port=6379, db=0, ttl=60)
