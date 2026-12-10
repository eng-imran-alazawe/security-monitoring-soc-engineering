# Architecture and telemetry engineering

A SOC is an operational capability, not a single product. Network sensors observe packets, endpoint agents observe host activity, runtime sensors observe kernel events, and a SIEM indexes and correlates telemetry. XDR extends detection and response across integrated domains. Security Onion and Wazuh have their own supported storage and management architectures; forwarding selected events into a separate Elastic deployment is an integration design, not an instruction to replace their internal indexers.

## Network and trust boundaries

| Segment | Example CIDR | Purpose |
|---|---|---|
| Management | 10.60.10.0/24 | Restricted administration and analyst access |
| Collection | 10.60.20.0/24 | Authenticated log transport and collectors |
| Workloads | 10.60.30.0/24 | Monitored endpoints and services |
| Capture | No IP required | Passive mirrored traffic interface |

Use a TAP or SPAN for visibility. Keep management access separate from capture; a passive interface cannot enforce blocking. Restrict collector ingress to enrolled sources, use TLS with certificate verification, and separate analyst read permissions from administrative write permissions. Synchronize clocks and retain original event timestamps alongside ingestion time. NAT and proxies complicate attribution; correlate asset identifiers, user and time, not IP alone.

## Event contract

The offline pipeline uses UTC-aware timestamp, unique event_id, source_ip, host, account, kind and outcome. Network and runtime events can enrich a finding but do not independently prove account compromise. Production adapters should preserve original event IDs, vendor rule IDs, raw evidence references and ECS fields. Reject malformed data into a restricted dead-letter queue instead of silently discarding it.

## Capacity and reliability

For an illustrative 500 events/s at 800 bytes/event, raw volume is 34.56 GB/day (decimal), before indexing overhead, replication and compression. Measure actual event sizes and peak rate before selecting storage. Track capture drops, queue depth, ingestion lag, agent heartbeat, index health and disk watermarks. Backpressure must be observable; a quiet dashboard during sensor failure is not evidence of safety. Define retention, restore tests and incident-specific legal holds separately.
