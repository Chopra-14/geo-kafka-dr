# Geo-Distributed Kafka Disaster Recovery Runbook

This runbook describes operational procedures for handling
Kafka disaster recovery failover using MirrorMaker2.

---

## Pre-Failover Checks

Before initiating failover, verify the following:

### 1. Verify Kafka Clusters

Check running containers:

```bash
docker ps
```

Ensure these services are healthy:

- kafka-us
- kafka-eu
- zookeeper-us
- zookeeper-eu
- mirrormaker2
- producer
- consumer
- dashboard

---

### 2. Verify Replication

Check replicated topics:

```bash
docker exec -it kafka-eu kafka-topics \
--list \
--bootstrap-server kafka-eu:9092
```

Expected replicated topics:

- us.orders
- us.user-events

---

### 3. Verify Monitoring APIs

Test dashboard APIs:

```bash
curl http://localhost:5000/api/status
```

```bash
curl http://localhost:5000/api/lag
```

```bash
curl http://localhost:5000/api/metrics
```

Ensure all endpoints return HTTP 200.

---

### 4. Verify Consumer Activity

Check consumer logs:

```bash
docker logs -f consumer
```

Verify messages are actively consumed.

---

## Failover Procedure

### Step 1 — Trigger Failover

Run:

```bash
curl -X POST http://localhost:5000/api/failover
```

Expected response:

```json
{
  "message": "Failover initiated"
}
```

---

### Step 2 — Stop US Cluster

Failover script executes:

```bash
docker stop kafka-us
```

---

### Step 3 — Consumer Failover

Consumer automatically switches
from US cluster to EU cluster.

Expected logs:

```txt
Connected to EU cluster
```

---

### Step 4 — Verify Metrics Generation

Check generated metrics:

```bash
docker exec -it dashboard sh -c "cat /app/dr-metrics.json"
```

Verify:

- RTO calculated
- RPO calculated
- active cluster = EU
- failover_completed = true

---

## Post-Failover Validation

### 1. Verify EU Cluster Availability

Run:

```bash
docker exec -it kafka-eu kafka-topics \
--list \
--bootstrap-server kafka-eu:9092
```

Ensure topics remain available.

---

### 2. Verify Consumer Continuity

Check consumer logs:

```bash
docker logs -f consumer
```

Ensure messages continue processing.

---

### 3. Verify Monitoring APIs

Test status endpoint:

```bash
curl http://localhost:5000/api/status
```

Expected:

```json
{
  "cluster_us_status": "DOWN",
  "cluster_eu_status": "HEALTHY",
  "mm2_status": "HEALTHY"
}
```

---

### 4. Verify Metrics API

Run:

```bash
curl http://localhost:5000/api/metrics
```

Ensure DR metrics are returned successfully.

---

## Rollback Plan

### Step 1 — Restart US Cluster

Run:

```bash
docker start kafka-us
```

---

### Step 2 — Verify Cluster Recovery

Run:

```bash
docker ps
```

Ensure kafka-us is healthy.

---

### Step 3 — Re-enable Replication

Restart MirrorMaker2 if necessary:

```bash
docker restart mirrormaker2
```

---

### Step 4 — Verify Topic Synchronization

Check replicated topics:

```bash
docker exec -it kafka-eu kafka-topics \
--list \
--bootstrap-server kafka-eu:9092
```

Ensure synchronization resumes successfully.

---

### Step 5 — Validate System Stability

Verify:

- producer logs
- consumer logs
- dashboard APIs
- replication health

System rollback complete.