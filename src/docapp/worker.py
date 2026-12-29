import time
from .db import get_conn, init_db, wait_for_db
from .normalize import normalize_document

def process_once(conn) -> bool:
    with conn.cursor() as cur:
        cur.execute(
            "SELECT id, title, raw_content FROM documents WHERE status='pending' ORDER BY id LIMIT 1 FOR UPDATE SKIP LOCKED"
        )
        row = cur.fetchone()
        if row is None:
            conn.commit()
            return False
        doc_id, title, content = row
        n = normalize_document(title, content)
        cur.execute(
            "UPDATE documents SET normalized_text=%s, slug=%s, word_count=%s, status='done', updated_at=now() WHERE id=%s",
            (n["normalized_text"], n["slug"], n["word_count"], doc_id),
        )
    conn.commit()
    print(f"normalized document {doc_id} slug={n['slug']}", flush=True)
    return True

def main():
    conn = wait_for_db()
    init_db(conn)
    print("worker started", flush=True)
    while True:
        if not process_once(conn):
            time.sleep(1)

if __name__ == "__main__":
    main()
