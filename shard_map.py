from redis_client import redis_client

def get_shard_override(user_id: int) -> str | None:
    return redis_client.get(f"shardmap:user:{user_id}")

def set_shard_override(user_id: int, shard_id: str):
    redis_client.set(f"shardmap:user:{user_id}", shard_id)
