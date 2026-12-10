# Security Monitoring & SOC Engineering

I approach security monitoring as an infrastructure engineering problem: establish reliable telemetry, normalize events, detect suspicious behavior, preserve evidence and support an accountable response. My practical Falco container-security research and network infrastructure work inform this design. The integrated SOC pipeline below is a reference implementation, not a claim of a live enterprise deployment.

```mermaid
flowchart LR
  N[SPAN or TAP] --> S[Suricata and Zeek]
  H[Endpoint logs] --> W[Wazuh]
  C[Container syscalls] --> F[Falco]
  S --> P[Normalization and transport]
  W --> P
  F --> P
  P --> E[Search and correlation]
  M[MISP intelligence] --> T[Analyst triage]
  E --> T
  T --> I[TheHive case]
  I --> R[Approved response and recovery]
```

## Engineering documentation

| Domain | Implementation |
|---|---|
| [Architecture](architecture/README.md) | Trust boundaries, telemetry contracts, sizing and failure modes |
| [Security Onion](security-onion/README.md) | Passive capture, sensor validation and investigation |
| [Wazuh](wazuh/README.md) | Agent lifecycle, file integrity and authentication telemetry |
| [Elastic](elastic/README.md) | ECS mapping, indexing, search and ingestion validation |
| [Network detection](network-detection/README.md) | Suricata signatures and Zeek connection analysis |
| [Threat intelligence](threat-intelligence/README.md) | MISP indicator lifecycle and enrichment |
| [Incident response](incident-response/README.md) | TheHive case workflow, evidence and containment |
| [Falco](falco/README.md) | Runtime detection and thesis evidence |
| [Automation](automation/README.md) | Executable offline event correlation and enrichment |
| [Investigation](scenarios/README.md) | Reproducible synthetic incident walkthrough |
| [Operations](operations/README.md) | Deployment gates, health checks and recovery |
| [Evidence](evidence/README.md) | Provenance and validation limitations |

## Reproduce the offline pipeline

Requires Python 3.10+; no cloud account, credentials or external dependencies.

```bash
python -m unittest discover -s tests -v
python automation/pipeline.py scenarios/events.json scenarios/indicators.json
```

Related projects: [DevSecOps](https://github.com/eng-imran-alazawe/devsecops-container-security), [Network security](https://github.com/eng-imran-alazawe/network-security-firewall-engineering), [Network infrastructure](https://github.com/eng-imran-alazawe/network-infrastructure-engineering).
