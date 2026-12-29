import os
import time
import psycopg

def get_conn():
    return psycopg.connect(os.environ["DATABASE_URL"])

def wait_for_db(retries: int = 15, delay: float = 2.0):
    """Return a live connection, retrying while Postgres starts (k8s/compose race)."""
    for attempt in range(1, retries + 1):
        try:
            return get_conn()
        except psycopg.OperationalError:
            if attempt == retries:
                raise
            time.sleep(delay)

SCHEMA = """
CREATE TABLE IF NOT EXISTS documents (
    id SERIAL PRIMARY KEY,
    title TEXT NOT NULL,
    raw_content TEXT NOT NULL,
    normalized_text TEXT,
    slug TEXT,
    word_count INT,
    status TEXT NOT NULL DEFAULT 'pending',
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
"""

def init_db(conn) -> None:
    with conn.cursor() as cur:
        cur.execute(SCHEMA)
    conn.commit()
