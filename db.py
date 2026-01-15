import psycopg2
from shard_router import get_shard_id
from db_config import SHARD_DB_MAP

# STEP #2: Establish connection to the appropriate shard

# Function to get a database connection based on user_id
def get_connection(user_id: int):
    shard_id = get_shard_id(user_id) # Get shard ID
    config = SHARD_DB_MAP[shard_id]  # Get DB config for the shard

    # Establish and return the database connection
    return psycopg2.connect(
        dbname=config["dbname"],
        host=config["host"],
        port=config["port"],
        user=config["user"],
        password=config["password"]
    )
