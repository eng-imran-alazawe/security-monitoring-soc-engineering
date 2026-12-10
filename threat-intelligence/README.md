# MISP: indicator lifecycle and enrichment

MISP organizes intelligence into events and typed attributes with provenance, distribution controls and tags. An indicator match is context, not proof of compromise. IP addresses can be shared, reassigned or associated with legitimate infrastructure. Evaluate source reliability, confidence, age and local sightings before escalation.

The offline indicator dataset uses documentation-only IP addresses, confidence and expiration. A production adapter would retrieve authorized MISP attributes using an authenticated API, honor sharing restrictions, normalize types, preserve attribute UUIDs and exclude expired or revoked indicators. Never publish restricted intelligence or API keys. The local pipeline performs exact IP matching and checks expiration at event time; it does not contact MISP or block traffic.

For analyst triage, retain the matched attribute, source, confidence, validity period and observed event reference. Reassess stale indicators and record false positives. Automated containment based solely on a low-confidence match is inappropriate.
