from contextlib import asynccontextmanager

import redis.asyncio as redis
from fastapi import FastAPI

redis_client = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True,
    protocol=2
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield
    await redis_client.aclose()


app = FastAPI(lifespan=lifespan)


@app.get("/")
async def home():
    return {"message": "FastAPI is running!"}


@app.get("/redis-status")
async def redis_status():
    try:
        await redis_client.ping()

        return {
            "status": "Redis подключён",
            "connected": True
        }

    except redis.RedisError:
        return {
            "status": "Redis недоступен",
            "connected": False
        }
