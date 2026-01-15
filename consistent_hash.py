import hashlib
import bisect

# STEP #3: Implement Consistent Hashing for shard distribution
class ConsistentHashRing:
    # Initialize the hash ring with given shards and number of replicas
    def __init__(self, shards, replicas=100):
        self.replicas = replicas
        self.ring = {}
        self.sorted_keys = []

        # Add each shard to the hash ring
        for shard in shards:
            self.add_shard(shard)

    # Hash function to compute the hash of a key
    def _hash(self, key: str) -> int:
        return int(hashlib.md5(key.encode()).hexdigest(), 16)

    # Add a shard to the hash ring
    def add_shard(self, shard_id: str):
        for i in range(self.replicas):
            key = self._hash(f"{shard_id}:{i}")
            self.ring[key] = shard_id
            self.sorted_keys.append(key)
        self.sorted_keys.sort()

    # Get the shard for a given key
    def get_shard(self, key: str) -> str:
        hashed_key = self._hash(key)
        idx = bisect.bisect(self.sorted_keys, hashed_key)
        if idx == len(self.sorted_keys):
            idx = 0
        return self.ring[self.sorted_keys[idx]]
