# Geo-Distributed Kafka Disaster Recovery System 🚀

A production-style geo-distributed Kafka Disaster Recovery (DR) platform using:

- Apache Kafka
- MirrorMaker 2
- Docker Compose
- Python
- Flask
- Confluent Kafka Client

This project demonstrates:

✅ Active-Passive Replication  
✅ Active-Active Replication  
✅ Disaster Recovery Automation  
✅ Failover-Aware Consumers  
✅ Offset Handling  
✅ Cycle Prevention  
✅ Monitoring APIs  
✅ RTO/RPO Metrics  

---

# Architecture Diagram 🌍

```txt
                +----------------------+
                |     Dashboard API    |
                |      Flask App       |
                +----------+-----------+
                           |
                           |
              +------------+------------+
              |                         |
              |                         |
      +-------v-------+         +-------v-------+
      |   Kafka US    | <-----> |   Kafka EU    |
      |   Cluster     |         |   Cluster     |
      +-------+-------+         +-------+-------+
              |                         |
              |                         |
        +-----v-------------------------v-----+
        |         MirrorMaker 2               |
        |     Active-Active Replication       |
        +-------------------------------------+

              +----------------------+
              | Producer Application |
              +----------------------+

              +----------------------+
              | Consumer Application |
              +----------------------+
```

---

# Features ✨

## Replication Modes

### Active-Passive

Topic:

```txt
orders
```

Replication:

```txt
US → EU
```

Replicated topic:

```txt
us.orders
```

---

### Active-Active

Topic:

```txt
user-events
```

Replication:

```txt
US ↔ EU
```

Replicated topics:

```txt
us.user-events
eu.user-events
```

---

# Project Structure 📁

```txt
geo-kafka-dr/
│
├── docker-compose.yml
├── .env.example
├── mm2.properties
├── README.md
├── RUNBOOK.md
├── cycle-prevention-evidence.txt
│
├── producer/
├── consumer/
├── dashboard/
└── scripts/
```

---

# Setup Instructions ⚙️

## 1. Clone Repository

```bash
git clone <your-repository-url>
cd geo-kafka-dr
```

---

## 2. Start Infrastructure

```bash
docker compose up -d
```

---

## 3. Verify Running Containers

```bash
docker ps
```

Expected containers:

- kafka-us
- kafka-eu
- zookeeper-us
- zookeeper-eu
- mirrormaker2
- producer
- consumer
- dashboard

---

# Kafka Topics 📌

| Topic | Purpose | Replication |
|---|---|---|
| orders | Active-passive orders data | US → EU |
| user-events | Active-active events | US ↔ EU |

---

# Producer Application 📤

The producer application:

- generates streaming messages
- publishes Kafka events
- supports both clusters
- continuously sends:
  - orders
  - user-events

Example logs:

```txt
Delivered to orders partition [0]
Delivered to user-events partition [0]
```

---

# Consumer Application 📥

The consumer application:

- consumes from US cluster
- detects failures
- automatically switches to EU cluster
- commits offsets safely
- minimizes duplication

Example failover logs:

```txt
Connected to EU cluster

[EU] Topic: us.orders
```

---

# Offset Handling ⚡

The consumer uses:

- consumer groups
- committed offsets
- manual commits

Configuration:

```python
'enable.auto.commit': False
```

Offsets are committed only after successful processing.

---

# Cycle Prevention 🚫🔄

MirrorMaker2 uses:

```properties
DefaultReplicationPolicy
```

This prevents recursive topic replication.

Verified:

✅ us.user-events exists  
❌ eu.us.user-events does NOT exist

---

# Dashboard APIs 🌐

## GET /api/status

Returns cluster health.

Example:

```json
{
  "cluster_us_status": "HEALTHY",
  "cluster_eu_status": "HEALTHY",
  "mm2_status": "HEALTHY"
}
```

---

## GET /api/lag

Returns replication lag.

Example:

```json
[
  {
    "topic": "orders",
    "lag": 0
  }
]
```

---

## POST /api/failover

Triggers automated disaster recovery failover.

Example:

```bash
curl -X POST http://localhost:5000/api/failover
```

---

## GET /api/metrics

Returns DR metrics from:

```txt
dr-metrics.json
```

---

# Disaster Recovery Automation 🚨

The failover script:

- stops US Kafka cluster
- verifies EU cluster
- switches consumer
- calculates metrics
- generates DR reports

Command:

```bash
curl -X POST http://localhost:5000/api/failover
```

---

# Metrics Calculation 📊

## Recovery Time Objective (RTO)

Formula:

```txt
RTO = recovery_end - failure_start
```

---

## Recovery Point Objective (RPO)

Formula:

```txt
RPO = produced - consumed
```

---

# Example Metrics File 📄

```json
{
  "failover_completed": true,
  "active_cluster": "EU",
  "recovery_time_objective_seconds": 10,
  "recovery_point_objective": 0,
  "replication_healthy": true,
  "consumer_failover": true
}
```

---

# Dockerized Services 🐳

Services included:

- kafka-us
- kafka-eu
- zookeeper-us
- zookeeper-eu
- mirrormaker2
- producer
- consumer
- dashboard

Managed using:

```bash
docker compose up -d
```

---

# Monitoring & Validation ✅

Verified:

✅ Active-passive replication  
✅ Active-active replication  
✅ Live message replication  
✅ Consumer failover  
✅ Offset handling  
✅ Cycle prevention  
✅ Disaster recovery automation  
✅ Metrics generation  

---

# Screenshots & Logs 📸

Include screenshots for:

- replicated topics
- consumer failover logs
- dashboard APIs
- producer logs
- metrics output
- MM2 replication

---

# Technologies Used 🛠️

- Apache Kafka
- MirrorMaker2
- Docker Compose
- Python
- Flask
- Confluent Kafka Client

---

# Author 👩‍💻

Konakalla Chopra Lakshmi Sathvika

GitHub:
 https://github.com/Chopra-14/geo-kafka-dr.git