from db import get_connection
from redis_client import redis_client

def get_user_by_id(user_id: int):
    conn = get_connection(user_id)
    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT user_id, email, name, created_at
                FROM users
                WHERE user_id = %s
                """,
                (user_id,)
            )
            return cur.fetchone()
    finally:
        conn.close()

def get_user_by_email_fast(email: str):
    user_id = redis_client.get(f"email:{email}")
    if not user_id:
        return None
    return get_user_by_id(int(user_id))
