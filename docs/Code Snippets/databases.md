---
title: Databases
icon: simple/postgresql
---

# Database Snippets

Reference queries and CLI commands for PostgreSQL (CloudNativePG) and Valkey / Redis.

---

## PostgreSQL & CloudNativePG

### CloudNativePG Cluster Health & Status

Using the `kubectl-cnpg` plugin (or running against the CNPG operator):

```bash title="Check CNPG Cluster Status"
kubectl cnpg status <cluster-name> -n <namespace>
```

```bash title="Trigger Immediate CNPG Backup"
kubectl cnpg backup <cluster-name> -n <namespace>
```

### Connect to PostgreSQL via psql

```bash title="Interactive psql session in cluster"
kubectl exec -it <postgres-pod-name> -n <namespace> -c postgres -- psql -U postgres -d <database-name>
```

### Active Queries and Connections

View currently running queries and client details:

```sql title="Active Running Queries"
SELECT
    pid,
    usename,
    client_addr,
    application_name,
    state,
    now() - query_start AS duration,
    query
FROM pg_stat_activity
WHERE state != 'idle'
  AND pid <> pg_backend_pid()
ORDER BY duration DESC;
```

### Top 10 Largest Tables with Total Size

Includes table data, indexes, and TOAST data:

```sql title="Table Sizes (Top 10)"
SELECT
    relname AS table_name,
    pg_size_pretty(pg_total_relation_size(c.oid)) AS total_size,
    pg_size_pretty(pg_relation_size(c.oid)) AS table_size,
    pg_size_pretty(pg_indexes_size(c.oid)) AS index_size
FROM pg_class c
LEFT JOIN pg_namespace n ON (n.oid = c.relnamespace)
WHERE nspname NOT IN ('pg_catalog', 'information_schema')
  AND c.relkind = 'r'
ORDER BY pg_total_relation_size(c.oid) DESC
LIMIT 10;
```

### Terminate a Hanging Query / Connection

```sql title="Cancel or Terminate Backend"
-- Gracefully cancel active query:
SELECT pg_cancel_backend(<pid>);

-- Forcefully terminate connection:
SELECT pg_terminate_backend(<pid>);
```

---

## Valkey & Redis

### Connect to Redis / Valkey CLI

```bash title="Open Redis CLI"
kubectl exec -it <valkey-pod-name> -n <namespace> -- redis-cli
```

### Memory Usage and Statistics

```bash title="Check Memory Utilization"
redis-cli INFO memory
```

### Scan for Largest Keys (`--bigkeys`)

Find which keys are consuming the most memory without locking the server:

```bash title="Find Large Keys"
redis-cli --bigkeys
```

### View Slow Queries

```bash title="Get Top 10 Slowest Queries"
redis-cli SLOWLOG GET 10
```

### Real-Time Command Stream (`MONITOR`)

> [!WARNING]
> Running `MONITOR` on a high-throughput production instance can degrade performance. Use briefly for debugging.

```bash title="Stream Redis Commands"
redis-cli MONITOR
```
