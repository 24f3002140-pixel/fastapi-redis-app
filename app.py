from fastapi import FastAPI, HTTPException
from redis import Redis
import os

app = FastAPI()

REDIS_HOST = os.getenv('REDIS_HOST', 'localhost')
REDIS_PORT = int(os.getenv('REDIS_PORT', 6379))
redis_client = Redis(host=REDIS_HOST, port=REDIS_PORT, decode_responses=True)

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