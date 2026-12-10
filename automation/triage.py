"""Offline synthetic authentication event correlation; no network access."""
import json
from collections import defaultdict, deque
from datetime import datetime, timedelta
from pathlib import Path


def correlate(events, threshold=3, window_seconds=300):
    """Return threshold crossings per source and account in a sliding window."""
    if threshold < 1 or window_seconds < 1:
        raise ValueError("Positive threshold and window required")
    buckets = defaultdict(deque)
    alerts = []
    ordered = sorted(events, key=lambda e: datetime.fromisoformat(e['timestamp']))
    for event in ordered:
        if event.get('outcome') != 'failure':
            continue
        now = datetime.fromisoformat(event['timestamp'])
        if now.tzinfo is None:
            raise ValueError('Timezone required')
        key = (event['source_ip'], event['account'])
        queue = buckets[key]
        while queue and now - queue[0] > timedelta(seconds=window_seconds):
            queue.popleft()
        queue.append(now)
        if len(queue) == threshold:
            alerts.append({'source_ip': key[0], 'account': key[1],
                           'timestamp': now.isoformat(), 'failures': len(queue)})
    return alerts


if __name__ == '__main__':
    import sys
    print(json.dumps(correlate(json.loads(Path(sys.argv[1]).read_text())), indent=2))
