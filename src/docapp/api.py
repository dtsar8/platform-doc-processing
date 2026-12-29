import os
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from .db import get_conn, init_db, wait_for_db

@asynccontextmanager
async def lifespan(app: FastAPI):
    conn = wait_for_db()
    try:
        init_db(conn)
    finally:
        conn.close()
    yield

app = FastAPI(title="doc-processing-api", lifespan=lifespan)

class DocumentIn(BaseModel):
    title: str
    content: str

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/documents", status_code=201)
def create_document(doc: DocumentIn):
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO documents (title, raw_content) VALUES (%s, %s) RETURNING id, status",
                (doc.title, doc.content),
            )
            row = cur.fetchone()
        conn.commit()
        return {"id": row[0], "status": row[1]}
    finally:
        conn.close()

@app.get("/documents/{doc_id}")
def get_document(doc_id: int):
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT id, title, normalized_text, slug, word_count, status FROM documents WHERE id = %s",
                (doc_id,),
            )
            row = cur.fetchone()
        if row is None:
            raise HTTPException(status_code=404, detail="document not found")
        keys = ["id", "title", "normalized_text", "slug", "word_count", "status"]
        return dict(zip(keys, row))
    finally:
        conn.close()
