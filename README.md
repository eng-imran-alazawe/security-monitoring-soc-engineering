# Security Monitoring & SOC Engineering

Engineering portfolio for defensive monitoring, detection engineering, event correlation and incident response. My practical container runtime security research complements my network infrastructure and security monitoring studies. The configurations and synthetic datasets in this repository are reference implementations, not claims of a deployed enterprise SOC.

```mermaid
flowchart LR
  N[Network sensor] --> S[SIEM]
  E[Endpoint agent] --> S
  F[Falco runtime events] --> S
  S --> T[Alert triage]
  I[MISP intelligence] --> T
  T --> C[TheHive case management]
  C --> R[Response and lessons learned]
```

| Domain | Documentation |
|---|---|
| SOC architecture | [Architecture](architecture/README.md) |
| Network monitoring | [Security Onion](security-onion/README.md) |
| Endpoint monitoring | [Wazuh](wazuh/README.md) |
| Search and correlation | [Elastic](elastic/README.md) |
| IDS and metadata | [Suricata and Zeek](network-detection/README.md) |
| Intelligence | [MISP](threat-intelligence/README.md) |
| Response | [TheHive](incident-response/README.md) |
| Runtime security | [Falco](falco/README.md) |
| Automation | [Event triage](automation/README.md) |
| Evidence | [Validation boundaries](evidence/README.md) |

## Related engineering projects
- [Network security](https://github.com/eng-imran-alazawe/network-security-firewall-engineering)
- [DevSecOps container security](https://github.com/eng-imran-alazawe/devsecops-container-security)
- [Network infrastructure](https://github.com/eng-imran-alazawe/network-infrastructure-engineering)
