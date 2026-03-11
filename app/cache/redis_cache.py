import redis
import json

redis_client = redis.Redis(
    host="localhost",
    port=6379,
    db=0,
    decode_responses=True
)

def set_cache(key, value, ttl):

    redis_client.setex(
        key,
        ttl,
        json.dumps(value)
    )


def get_cache(key):

    value = redis_client.get(key)

    if value:
        return json.loads(value)

    return None