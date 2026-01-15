NUM_SHARDS = 3

# STEP #2.1: Determine shard ID based on user_id

# Function to calculate the shard ID
# For simplicity, we use a modulo operation
# def get_shard_id(user_id: int) -> int:
#     if user_id < 0:
#         raise ValueError("user_id must be positive")
#     return user_id % NUM_SHARDS

from consistent_hash import ConsistentHashRing

# Initialize consistent hash ring with shard identifiers
SHARDS = ["shard_users_1", "shard_users_2", "shard_users_3", "shard_users_4"]

# Create the consistent hash ring
hash_ring = ConsistentHashRing(SHARDS)

# Function to get shard ID using consistent hashing
def get_shard_id(user_id: int) -> str:
    return hash_ring.get_shard(str(user_id))
