 #start from cloud/app/metrics.py

 from prometheus_client import Counter, Histogram
from fastapi import FastAPI, Request, HTTPException
from .db import init_db, write_event
from .metrics import REQUEST_COUNT, REQUEST_LATENCY
import time, os, asyncpg, json

app = FastAPI()

@app.on_event("startup")
async def startup():
    await init_db()

@app.post("/ingest")
async def ingest(request: Request):
    start = time.time()
    try:
        payload = await request.json()
        await write_event(payload)
        return {"status": "ok"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
    finally:
        REQUEST_COUNT.inc()
        REQUEST_LATENCY.observe(time.time() - start)

@app.get("/healthz")
async def health():
    return {"status": "healthy"}

POOL = None

