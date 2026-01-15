# 🧩 Sharded User Service (PostgreSQL + Redis)

This repository demonstrates a **hands-on implementation of database sharding fundamentals**, built step by step to expose real-world trade-offs in distributed data systems.

The project intentionally avoids “magic frameworks” and instead implements sharding **explicitly at the application layer** to build deep understanding.

---

## 📌 What This Project Demonstrates

This system implements:

* Application-level database sharding
* Deterministic shard routing
* Sharded reads & writes
* Fan-out reads and why they don’t scale
* Redis-based secondary indexing
* Dual-write consistency trade-offs
* Consistent hashing for shard stability
* Redis-backed shard-map indirection
* Hot shard mitigation strategies

This is **not a toy example** — these patterns mirror real production systems.

---

## 🏗️ Architecture Overview

### High-Level Flow

```
Client Request
     ↓
Shard Router
     ↓
Shard Map Override (Redis, optional)
     ↓
Consistent Hashing
     ↓
PostgreSQL Shard
```

### Read Optimization (Email Lookup)

```
email → Redis (email → user_id)
              ↓
           Shard Router
              ↓
          PostgreSQL Shard
```

---

## 🧠 Key Design Decisions

| Area                | Decision                         |
| ------------------- | -------------------------------- |
| Sharding model      | Application-level                |
| Shard key           | `user_id`                        |
| Source of truth     | PostgreSQL                       |
| Secondary index     | Redis                            |
| Consistency model   | Eventual consistency (Redis)     |
| Resharding strategy | Consistent hashing + indirection |
| Hot shard handling  | Per-user shard overrides         |

---

## 📂 Project Structure

```
sharded_app/
│
├── consistent_hash.py      # Consistent hashing ring implementation
├── shard_router.py         # Core routing logic (override + hashing)
├── shard_map.py            # Redis-backed shard-map indirection
├── db_config.py            # Physical shard connection configs
├── db.py                   # Shard-aware DB connection helper
├── redis_client.py         # Redis connection
├── user_repo.py            # Sharded read/write operations
│
├── README.md               # You are here
└── requirements.txt        # Dependencies
```

---

## ⚙️ Prerequisites

You need the following running **locally**:

* PostgreSQL
* Redis
* Python 3.9+

### Python Dependencies

```bash
pip install psycopg2-binary redis
```

---

## 🗄️ Database Setup

Create **multiple PostgreSQL databases**, each acting as a shard:

```bash
createdb shard_users_1
createdb shard_users_2
createdb shard_users_3
```

Create the same schema in each shard:

```sql
CREATE TABLE users (
  user_id BIGINT PRIMARY KEY,
  email TEXT NOT NULL,
  name TEXT NOT NULL,
  created_at TIMESTAMP DEFAULT now()
);
```

⚠️ **Important**
All writes must go through application routing logic.
Manual inserts will break consistency.

---

## 🔀 Shard Routing Logic

### 1. Shard-Map Override (Redis)

```text
shardmap:user:{user_id} → shard_id
```

If present, this **forces routing** to a specific shard.

---

### 2. Consistent Hashing (Fallback)

If no override exists:

```text
hash(user_id) → hash ring → nearest shard
```

This minimizes data movement when shards are added or removed.

---

## ✍️ Writing Data

```python
create_user(user_id, email, name)
```

Write flow:

1. Determine shard
2. Insert into PostgreSQL (source of truth)
3. Update Redis secondary index (`email → user_id`)

Redis failures do **not** block writes.

---

## 📖 Reading Data

### Fast Path (Recommended)

```python
get_user_by_id(user_id)
```

* Hits exactly one shard
* O(1) scalability

---

### Email Lookup (Optimized)

```python
get_user_by_email_fast(email)
```

Flow:

```
Redis → user_id → shard → PostgreSQL
```

Avoids fan-out reads entirely.

---

### Fan-Out Reads (Educational Only)

```python
get_user_by_email(email)
```

Queries **all shards**.
Included only to demonstrate why this approach does not scale.

---

## 🔥 Hot Shard Mitigation

If a user or tenant overloads a shard:

```python
set_shard_override(user_id, "shard_users_4")
```

This:

* Moves only that user
* Avoids global reshuffling
* Requires no downtime

This capability is unlocked by **shard-map indirection**.

---

## ⚠️ Consistency & Failure Handling

This system intentionally accepts **eventual consistency** for Redis:

* PostgreSQL is the source of truth
* Redis is rebuildable
* Dual writes are not transactional
* Redis failures degrade reads, not writes

This mirrors real-world trade-offs.

---

## 🚧 Known Limitations (By Design)

* No cross-shard transactions
* No joins across shards
* No automatic resharding
* No background reindex jobs
* No metrics pipeline (yet)

These are deliberate omissions to keep fundamentals clear.

---

## 🧪 Educational Focus

This project prioritizes:

* Explicit routing logic
* Visible failure modes
* Operational realism
* System design clarity

It is designed for:

* Learning sharding deeply
* System design interview prep
* Architectural experimentation

---

## 🚀 Next Steps (Optional Extensions)

* Deploy shards on AWS (EC2 / RDS)
* Add per-shard metrics
* Implement background Redis rebuilds
* Introduce read replicas
* Add an HTTP API layer
* Simulate cross-region latency

---

## 🧠 Final Takeaway

> **Sharding is not a database feature.
> It is a long-term architectural commitment.**
