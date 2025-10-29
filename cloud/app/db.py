import os, asyncpg, json

POOL = None

db.py

async def init_db():
    global POOL
    POOL = await asyncpg.create_pool(
        dsn=os.getenv("DATABASE_URL", "postgresql://postgres:postgres@db:5432/telemetry")
    )
    async with POOL.acquire() as conn:
        await conn.execute("""
            CREATE TABLE IF NOT EXISTS events(
              id SERIAL PRIMARY KEY,
              ts TIMESTAMP DEFAULT NOW(),
              payload JSONB NOT NULL
            );
        """)

async def write_event(payload: dict):
    async with POOL.acquire() as conn:
        await conn.execute("INSERT INTO events(payload) VALUES($1);", json.dumps(payload))

