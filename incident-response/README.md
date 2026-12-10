# TheHive: incident investigation and case management

An alert is a detection output; a case is an accountable investigation. TheHive supports case tasks, observables and evidence references. A production integration should authenticate to the installed API version, deduplicate alerts using stable source references, restrict case access and respect evidence retention. The offline pipeline produces a case candidate, not an actual TheHive API request.

## Investigation workflow

1. Validate source telemetry and clock accuracy; identify affected host, account and time window.
2. Review failed authentication followed by success, logon type, authorized maintenance and asset ownership. An IP match alone does not establish attacker identity.
3. Preserve original event references, record confidence and document alternative explanations. Map repeated authentication attempts to MITRE ATT&CK T1110 only as a hypothesis until context supports it.
4. Escalate according to severity and asset criticality. Account disablement, network isolation and credential rotation require authorized approval and impact assessment.
5. Verify recovery, monitor recurrence, document lessons and tune detection logic without suppressing unrelated activity.

Case records should include owner, severity, status, timeline, observables, evidence references, decisions and approval history. Do not copy passwords, tokens or private packet payloads into public documentation.
