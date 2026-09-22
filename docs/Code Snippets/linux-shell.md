---
title: Linux & Shell
icon: material/linux
---

# Linux & Shell Snippets

Commands for system diagnostics, storage auditing, networking inspection, and shell utilities.

---

## Systemd & Services

### View Logs for a Specific Service

```bash title="Follow systemd service logs"
journalctl -u <unit-name> -f -n 100 --no-pager
```

### List All Failed Services

```bash title="List failed systemd units"
systemctl --failed
```

### Check Resource Usage by Service (cgroup)

```bash title="Service cgroup resource utilization"
systemd-cgtop
```

---

## Networking & Ports

### Inspect Listening TCP & UDP Ports

```bash title="Active listening sockets with process IDs"
ss -tulpn
```

### Test HTTP Endpoints with Headers and Timing

```bash title="Verbose HTTP Request Timing"
curl -w "\nHTTP Status: %{http_code}\nTime Total: %{time_total}s\nDNS Lookup: %{time_namelookup}s\nConnect Time: %{time_connect}s\n" -so /dev/null https://<domain-or-ip>
```

### Quick Local Port Forwarding via SSH

```bash title="SSH Local Port Forward"
ssh -N -L <local-port>:localhost:<remote-port> <user>@<remote-host>
```

---

## Disk & Filesystem

### Find Largest Directories

```bash title="Top 10 largest subdirectories"
du -h --max-depth=1 /path/to/inspect 2>/dev/null | sort -hr | head -n 10
```

### Find Files Larger than 500 MB

```bash title="Find large files"
find / -xdev -type f -size +500M -exec ls -lh {} + 2>/dev/null | awk '{print $5, $9}' | sort -hr
```

### Filesystem Usage with Type and Inodes

```bash title="Disk and inode usage"
df -hT
df -i
```

---

## Memory & System Health

### Memory Usage Breakdown

```bash title="Human-readable memory summary"
free -h -w
```

### Top 10 Memory-Consuming Processes

```bash title="Top processes by RSS memory"
ps aux --sort=-%mem | head -n 11
```

### Instant HTTP Server in Current Directory

```bash title="Quick Python HTTP Server"
python3 -m http.server 8080
```
