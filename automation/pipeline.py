"""Offline SOC reference: validate, deduplicate, correlate and enrich synthetic events."""
import argparse
import ipaddress
import json
from collections import defaultdict, deque
from datetime import datetime, timedelta, timezone
from pathlib import Path


def timestamp(value):
    dt = datetime.fromisoformat(value.replace('Z', '+00:00'))
    if dt.tzinfo is None:
        raise ValueError('Timezone required')
    return dt.astimezone(timezone.utc)


def correlate(events, indicators, threshold=3, window_seconds=300):
    if threshold < 1 or window_seconds < 1:
        raise ValueError('Positive threshold and window required')
    unique = {}
    for raw in events:
        e = dict(raw)
        for field in ('event_id', 'host', 'account', 'kind', 'outcome'):
            if not isinstance(e[field], str) or not e[field]:
                raise ValueError(f'Invalid {field}')
        e['source_ip'] = str(ipaddress.ip_address(e['source_ip']))
        e['timestamp'] = timestamp(e['timestamp'])
        if e['event_id'] in unique and unique[e['event_id']] != e:
            raise ValueError('Conflicting duplicate event ID')
        unique[e['event_id']] = e
    intel = defaultdict(list)
    for item in indicators:
        intel[str(ipaddress.ip_address(item['ip']))].append(item)
    queues = defaultdict(deque)
    findings = []
    window = timedelta(seconds=window_seconds)
    for e in sorted(unique.values(), key=lambda x: (x['timestamp'], x['event_id'])):
        if e['kind'] != 'authentication':
            continue
        key = (e['host'], e['account'], e['source_ip'])
        q = queues[key]
        while q and e['timestamp'] - q[0]['timestamp'] > window:
            q.popleft()
        if e['outcome'] == 'failure':
            q.append(e)
            if len(q) != threshold:
                continue
            reason = 'authentication_threshold'
        elif e['outcome'] == 'success' and len(q) >= threshold:
            reason = 'success_after_failures'
        else:
            continue
        matches = [i['id'] for i in intel[e['source_ip']]
                   if timestamp(i['valid_from']) <= e['timestamp'] < timestamp(i['expires'])]
        findings.append({'reason': reason, 'host': e['host'], 'account': e['account'],
                         'source_ip': e['source_ip'], 'timestamp': e['timestamp'].isoformat(),
                         'evidence_ids': list(dict.fromkeys([x['event_id'] for x in q] + [e['event_id']])),
                         'indicator_ids': matches, 'status': 'requires_analyst_review'})
        if reason == 'success_after_failures':
            q.clear()
    return findings


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('events', type=Path)
    p.add_argument('indicators', type=Path)
    args = p.parse_args()
    print(json.dumps(correlate(json.loads(args.events.read_text(encoding='utf-8')),
                               json.loads(args.indicators.read_text(encoding='utf-8'))), indent=2))


if __name__ == '__main__':
    main()
