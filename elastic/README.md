# Elastic: indexing, normalization and detection

Elasticsearch stores searchable documents in indices; Logstash transforms and routes events; Kibana provides investigation and visualization. Elastic Agent or Beats can collect telemetry. ECS standardizes field names across sources. Use `@timestamp` as a date, `source.ip` as an IP field, `user.name` and `event.outcome` as keywords. Incorrect mappings can cause ingestion rejection or misleading aggregations.

The mapping in `mapping.json` is a reference for a dedicated test index. Apply it only to an authorized test cluster using authenticated Kibana Dev Tools or an approved API client. Never disable TLS verification or commit credentials.

```http
PUT soc-reference-v1
```

Use the mapping file as the request body. Index a synthetic document, refresh only if necessary for a controlled test, and query it with Kibana KQL:

```text
event.category: authentication and event.outcome: failure
source.ip: "192.0.2.10" and user.name: "demo"
```

KQL filters documents; it does not count failures by itself. A threshold rule must group by source and account, specify a time window and define suppression. The offline Python implementation demonstrates this logic independently of Elastic. Production rule schedules must account for ingestion delay and duplicate events.

Use lifecycle policies to manage rollover and retention; monitor rejected documents, mapping conflicts, cluster health and ingestion lag. Restrict analyst roles to required indices. A green cluster does not guarantee all sources are sending data. Live indexing and KQL execution are not verified here.
