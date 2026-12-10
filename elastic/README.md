# Elastic Stack and event correlation
Elasticsearch indexes structured events; Logstash can transform and route records; Kibana supports search, dashboards and investigation. Beats or Elastic Agent can collect telemetry. These components do not by themselves guarantee detection coverage.

Normalize fields using Elastic Common Schema where appropriate. Map IP addresses as ip fields and timestamps as dates. Use keyword fields for exact matching and text fields for full-text search. Index lifecycle policies manage retention and rollover. Limit access by role and protect credentials outside source control.

The included Kibana Query Language examples assume ECS-compatible fields. KQL filters records; it does not aggregate them. Use a threshold rule or aggregation to detect repeated failures within a defined window, then review legitimate service accounts and shared addresses. Verify field mappings before using queries.
