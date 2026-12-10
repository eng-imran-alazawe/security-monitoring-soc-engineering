# Reproducible investigation: repeated authentication failures followed by success

The dataset is synthetic and uses documentation addresses. At 10:00, 10:01 and 10:02 UTC, three failed authentications occur for the same host, account and source. At 10:03 a successful authentication occurs. The indicator is valid during the observed interval. The pipeline should produce two findings, preserve event IDs e1 through e4 in the second finding, and attach the synthetic indicator ID.

Run the pipeline from the repository root. Inspect the JSON findings, then compare the evidence IDs with the input. This models an analyst pivot from a threshold alert to a potentially significant successful login. It does not establish compromise: check authentication method, logon type, user confirmation, maintenance context and subsequent endpoint activity. In a real SOC, preserve raw events and create a case candidate for review. Do not automatically disable accounts based on this demonstration.

The tests cover expiration, duplicates, conflicting IDs, host separation, ordering, invalid IPs and the expected finding sequence. No real incident or live MISP/TheHive integration is represented.
