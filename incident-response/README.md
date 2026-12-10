# TheHive and incident response
TheHive supports alert triage, cases, observables, tasks and investigation tracking. A case should record affected assets, timeline, severity, evidence, analyst decisions and response authorization. Integrations with enrichment services require authenticated APIs and careful handling of sensitive observables.

## Response workflow
Validate the alert against raw evidence; determine scope and business impact; preserve relevant logs; obtain authorization for containment; eradicate the cause; restore service; verify recovery; record lessons learned. Keep an audit trail and distinguish observed facts from hypotheses. Avoid automated containment solely on an unverified indicator.

MITRE ATT&CK can classify observed behavior. Repeated failed authentication may warrant investigation of T1110 (Brute Force), but a failed login alone is insufficient. An interactive shell may relate to T1059.004 (Unix Shell) depending on context. These mappings are analytical hypotheses, not confirmed attacks.
