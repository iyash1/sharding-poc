from db import get_connection
from redis_client import redis_client
import logging

def create_user(user_id: int, email: str, name: str):
    conn = get_connection(user_id)
    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO users (user_id, email, name)
                VALUES (%s, %s, %s)
                """,
                (user_id, email, name)
            )
        conn.commit()
    finally:
        conn.close()

    try:
        redis_client.set(f"email:{email}", user_id)
    except Exception as e:
        logging.error(
            "Redis write failed for user_id=%s email=%s error=%s",
            user_id, email, e
        )
