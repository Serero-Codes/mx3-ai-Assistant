import os
from dotenv import load_dotenv
import psycopg

load_dotenv()
db_url = os.environ["DATABASE_URL"]

with psycopg.connect(db_url) as conn:
    with conn.cursor() as cur:
        cur.execute("SELECT COUNT(*) FROM chat_sessions;")
        print("chat_sessions:", cur.fetchone()[0])
        cur.execute("SELECT COUNT(*) FROM chat_messages;")
        print("chat_messages:", cur.fetchone()[0])
        cur.execute("SELECT COUNT(*) FROM rag_retrievals;")
        print("rag_retrievals:", cur.fetchone()[0])