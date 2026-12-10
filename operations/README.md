# SOC operations and deployment acceptance

Before deployment, document authorized monitoring scope, network paths, data classification, retention, expected throughput, service accounts and rollback procedures. Deploy vendor-supported versions in an isolated environment first. Validate each source independently before forwarding selected events into a correlation layer.

| Failure | Diagnostic sequence | Acceptance criterion |
|---|---|---|
| Missing network events | Mirror, NIC counters, capture, parser, ingestion | Controlled flow visible at each stage |
| Missing endpoint events | Agent service, enrollment, log source, manager rule | Controlled event attributed to correct host |
| Index rejection | Transport, authentication, mapping, disk health | Test event searchable with correct types |
| Runtime alert absent | Driver, rule load, event drops, container context | Authorized test produces expected alert |
| Duplicate alerts | Source IDs, retry behavior, correlation window | Replayed event does not inflate count |
| Intelligence mismatch | Indicator type, validity, normalization | Valid synthetic indicator matches; expired does not |

Monitor telemetry freshness and loss separately from alert volume. Back up configuration, rules and case metadata according to vendor procedures; test restoration in isolation. Use least privilege, encrypted transport, secret rotation and audited administrative changes. Tune detection with documented false-positive examples and regression tests. All live acceptance criteria above are proposed checks, not measured results.
