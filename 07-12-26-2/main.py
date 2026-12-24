from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from redis.asyncio import Redis

from services.redis_service import RedisService


redis_client = None
templates = Jinja2Templates(directory="templates")


@asynccontextmanager
async def lifespan(app: FastAPI):
    global redis_client

    redis_client = Redis.from_url(
        "redis://localhost:6379",
        decode_responses=True
    )

    await redis_client.ping()

    yield

    await redis_client.aclose()


app = FastAPI(lifespan=lifespan)


def get_redis_service() -> RedisService:
    return RedisService(redis_client)


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    client_id = request.client.host

    service = get_redis_service()

    # Увеличиваем счётчик
    await service.increment_visits(client_id)

    # Получаем актуальное количество посещений
    visits = await service.get_visits(client_id)

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "visits": visits
        }
    )


@app.get("/visits/count")
async def get_visits(request: Request):
    client_id = request.client.host

    service = get_redis_service()

    # Получаем количество посещений
    visits = await service.get_visits(client_id)

    return {
        "client": client_id,
        "visits": visits
    }
