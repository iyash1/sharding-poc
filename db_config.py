# STEP #2.2 : Database configurations for each shard

SHARD_DB_MAP = {
    0: {
        "dbname": "shard_users_1",
        "host": "localhost",
        "port": 5432,
        "user": "postgres",
        "password": "admin"
    },
    1: {
        "dbname": "shard_users_2",
        "host": "localhost",
        "port": 5432,
        "user": "postgres",
        "password": "admin"
    },
    2: {
        "dbname": "shard_users_3",
        "host": "localhost",
        "port": 5432,
        "user": "postgres",
        "password": "admin"
    }
}
