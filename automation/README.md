# Detection engineering and offline automation

`pipeline.py` validates event identities, IP addresses and timezone-aware timestamps, rejects conflicting duplicates, sorts events and groups authentication failures by host, account and source IP. A deque removes failures older than the configured window. It emits a threshold finding and a separate success-after-failures finding, enriches each with time-valid indicators and retains evidence IDs. It never blocks an address or modifies an account.

```bash
python automation/pipeline.py scenarios/events.json scenarios/indicators.json
python -m unittest discover -s tests -v
```

Sorting is O(n log n); deque processing is amortized O(n), excluding output and indicator matching. The batch implementation retains all unique events in memory. A production streaming implementation needs bounded group state, durable deduplication, event-time watermarks, late-event handling, suppression, secure delivery and monitoring. Exact IP matching is intentionally narrower than CIDR or domain matching. Thresholds must be tuned against local baselines; shared NAT addresses and legitimate password mistakes can cause false positives.
