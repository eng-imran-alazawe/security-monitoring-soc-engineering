# Security Onion: network visibility and investigation

Security Onion integrates network monitoring and investigation capabilities. Suricata produces signature alerts, Zeek generates protocol metadata, and packet capture provides deeper evidence where configured. Select standalone or distributed architecture based on throughput and retention. Use the supported installation and configuration workflow for the installed release rather than editing managed service files directly.

## Sensor acceptance procedure

Connect a management NIC to the restricted management network and a dedicated capture NIC to a bidirectional SPAN or TAP. Check that the switch mirror includes both ingress and egress; oversubscribed mirrors can lose packets. VLAN tags may be stripped by mirror configuration or NIC offload. Verify that the monitored flow appears before tuning detection rules.

```bash
ip -br link
ip -s link show dev eth1
sudo tcpdump -ni eth1 -c 20 'host 192.0.2.10'
```

`ip -br link` lists interface state in brief format. `ip -s link` exposes counters; compare deltas during a controlled flow. tcpdump uses `-n` to avoid name resolution, `-i` to select the interface and `-c` to bound capture. Substitute the actual capture interface and authorized test address. These commands do not configure Security Onion.

## Investigation

Start with alert timestamp, signature, sensor, source and destination. Pivot to Zeek connection records using the five-tuple and time; check duration, bytes, connection state and direction. Review DNS and TLS metadata if available. Retrieve only the relevant packet interval under access control. A missing payload can result from encryption, capture truncation or packet loss. Record the evidence reference, confidence and disposition; do not export raw private traffic to GitHub.

If alerts disappear, check mirror configuration, interface counters, sensor health, rule loading and ingestion delay in that order. Live Security Onion installation and throughput remain unverified here.
