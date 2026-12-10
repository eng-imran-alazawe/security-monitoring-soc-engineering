# Falco: container runtime security

Falco observes runtime events through a supported kernel driver such as modern eBPF and evaluates rules against syscall and container context. It complements image scanning and admission policies: a clean image scan does not guarantee safe runtime behavior. Falco alerts rather than automatically preventing activity unless integrated with a separate response mechanism.

## Practical thesis evidence

My Ubuntu-based container security experiment used Falco 0.45.2 with modern eBPF and an Alpine container. Existing rules detected an interactive shell (NOTICE) and access to a sensitive file (WARNING). Outbound activity initially did not produce the intended alert; a custom rule was required. The experiment demonstrates selected runtime visibility, not complete detection coverage or throughput. See the linked DevSecOps thesis repository for original evidence.

The following newly authored reference rule is not the original thesis rule. It observes successful IPv4 connect events from containers. It is deliberately broad and can generate benign alerts; nonblocking connections may not match the successful-return condition.

```yaml
- rule: Reference container outbound connection
  desc: Observe successful IPv4 connect calls in containers
  condition: evt.type = connect and evt.dir = < and evt.rawres = 0 and container.id != host and fd.type = ipv4
  output: "Container connection (container=%container.id process=%proc.name connection=%fd.name)"
  priority: WARNING
  source: syscall
```

Validate fields and rule syntax against the installed release before loading. For systemd deployments, `sudo journalctl -u falco --since '10 minutes ago'` inspects recent output. Containerized deployments use their own logging path. Check driver health, dropped events, rule loading and container metadata availability before concluding that a missing alert means no activity. Forward selected structured alerts with stable host and container identity; avoid treating process names as unique identities.
