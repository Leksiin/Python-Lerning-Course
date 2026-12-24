from redis.asyncio import Redis


class RedisService:
    def __init__(self, redis: Redis):
        self.redis = redis

    async def increment_visits(self, client_id: str) -> int:
        """Увеличивает счётчик посещений клиента."""
        key = f"visits:{client_id}"
        count = await self.redis.incr(key)
        return count

    async def get_visits(self, client_id: str) -> int:
        """Получает количество посещений клиента."""
        key = f"visits:{client_id}"
        count = await self.redis.get(key)
        return int(count) if count else 0
