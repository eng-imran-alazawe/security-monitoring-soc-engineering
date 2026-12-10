# Falco runtime security
Falco evaluates runtime events against rules using supported kernel instrumentation. Rules contain a condition, output and priority. Container context helps distinguish container activity from host activity. Runtime detection complements image scanning and admission policies rather than replacing them.

## Practical thesis evidence
My container security experiment used Falco with modern eBPF on Ubuntu and an Alpine container. Existing rules detected an interactive shell (NOTICE) and access to a sensitive file (WARNING). Outbound activity did not initially produce the intended alert; a custom rule was required. The experiment covered three selected activities, not comprehensive detection coverage or production throughput.

The reference rule below is newly authored and is not represented as the original thesis rule. It detects a successful IPv4 connect syscall from a container. This is intentionally broad for controlled testing and requires tuning to avoid excessive noise. Validate supported fields and event sources against the installed Falco release before enabling it. `sudo journalctl -u falco --since '10 minutes ago'` inspects logs for a systemd-based installation; containerized deployments use their own logging path.
