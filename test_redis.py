from app.redis_client import redis_client

redis_client.set("name", "Vignesh")

print(redis_client.get("name"))