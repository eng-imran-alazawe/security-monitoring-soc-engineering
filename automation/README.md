# Offline detection engineering
Run `python automation/triage.py automation/events.json` from the repository root. The script parses synthetic JSON authentication events, sorts them by timestamp and groups failed events by source IP and account. A deque retains only events inside a five-minute sliding window. The default threshold is three failures; an alert is emitted when the count crosses that threshold. Successful events are ignored, not treated as proof of safety.

Sorting costs O(n log n); window processing is O(n) amortized. Memory depends on active groups and retained events. Production implementations require schema validation, bounded state, event deduplication, late-event handling, suppression, secure storage and alert delivery. This is an offline demonstration, not a production SIEM or automatic blocking system.

Run `python -m unittest discover -s tests -v` to validate threshold crossing, expiration and account separation.
