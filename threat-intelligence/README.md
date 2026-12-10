# MISP threat intelligence
MISP organizes intelligence into events and attributes such as IP addresses, domains and file hashes. Tags, confidence, distribution restrictions and sightings provide context. Indicators may expire or be shared by legitimate services; a match is an investigative lead rather than proof of compromise.

Ingest approved feeds, normalize indicators, deduplicate, record provenance and expiration, and restrict sharing according to classification. Correlate indicators against DNS, connection and endpoint telemetry. Validate context before blocking. The sample indicator uses a reserved documentation IP address and is not real threat intelligence. API keys belong in a secret store, never in Git.
