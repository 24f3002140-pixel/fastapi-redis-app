from fastapi import FastAPI, HTTPException
from redis import Redis
import os

app = FastAPI()

# THIS IS THE KEY FIX - Use REDIS_URL for Render
REDIS_URL = os.getenv('REDIS_URL', 'redis://localhost:6379')
redis_client = Redis.from_url(REDIS_URL, decode_responses=True)

@app.get("/healthz")
async def health_check():
    try:
        redis_client.ping()
        return {"status": "ok", "redis": "up"}
    except Exception as e:
        return {"status": "ok", "redis": "down", "error": str(e)}

@app.post("/hit/{key}")
async def increment_counter(key: str):
    try:
        count = redis_client.incr(key)
        return {"key": key, "count": count}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Redis error: {str(e)}")

@app.get("/count/{key}")
async def get_counter(key: str):
    try:
        count = redis_client.get(key)
        if count is None:
            count = 0
        else:
            count = int(count)
        return {"key": key, "count": count}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Redis error: {str(e)}")