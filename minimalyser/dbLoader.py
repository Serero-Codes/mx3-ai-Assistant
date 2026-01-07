import os
from psycopg_pool import ConnectionPool

DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL not found in environment")

pool = ConnectionPool(conninfo=DATABASE_URL, min_size=1, max_size=10)


def create_chat_session(behavior_id: int):
    """
    Inserts a row into chat_sessions and returns session UUID.
    """
    sql = """
        INSERT INTO chat_sessions (behavior_id)
        VALUES (%s)
        RETURNING id;
    """
    with pool.connection() as conn:
        with conn.cursor() as cur:
            cur.execute(sql, (behavior_id,))
            (session_id,) = cur.fetchone()
        conn.commit()
    return session_id


def touch_chat_session(session_id):
    """
    Updates updated_at for an existing session.
    """
    sql = "UPDATE chat_sessions SET updated_at = NOW() WHERE id = %s;"
    with pool.connection() as conn:
        with conn.cursor() as cur:
            cur.execute(sql, (session_id,))
        conn.commit()


def insert_message(session_id, role: str, content: str):
    sql = """
        INSERT INTO chat_messages (session_id, role, content)
        VALUES (%s, %s, %s);
    """
    with pool.connection() as conn:
        with conn.cursor() as cur:
            cur.execute(sql, (session_id, role, content))
        conn.commit()


def insert_rag_retrieval(session_id, query: str, top_k: int, context_text: str):
    sql = """
        INSERT INTO rag_retrievals (session_id, query, top_k, context_text)
        VALUES (%s, %s, %s, %s);
    """
    with pool.connection() as conn:
        with conn.cursor() as cur:
            cur.execute(sql, (session_id, query, top_k, context_text))
        conn.commit()