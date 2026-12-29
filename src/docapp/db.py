import os
import psycopg

def get_conn():
    return psycopg.connect(os.environ["DATABASE_URL"])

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
