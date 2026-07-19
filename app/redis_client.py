from upstash_redis import Redis
from app.config import KV_REST_API_URL, KV_REST_API_TOKEN

redis_client = Redis(
    url=KV_REST_API_URL,
    token=KV_REST_API_TOKEN,
)