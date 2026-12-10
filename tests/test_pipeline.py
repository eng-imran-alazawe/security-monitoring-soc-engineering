import json
import unittest
from pathlib import Path
from automation.pipeline import correlate

ROOT = Path(__file__).resolve().parents[1]

class PipelineTests(unittest.TestCase):
    def setUp(self):
        self.events = json.loads((ROOT / 'scenarios/events.json').read_text())
        self.intel = json.loads((ROOT / 'scenarios/indicators.json').read_text())

    def test_threshold_and_success(self):
        result = correlate(self.events, self.intel)
        self.assertEqual([x['reason'] for x in result], ['authentication_threshold', 'success_after_failures'])
        self.assertEqual(result[1]['evidence_ids'], ['e1','e2','e3','e4'])

    def test_duplicate(self):
        self.assertEqual(correlate(self.events + [self.events[0]], self.intel), correlate(self.events, self.intel))

    def test_expired_indicator(self):
        self.intel[0]['expires'] = '2026-01-01T09:00:00Z'
        self.assertEqual(correlate(self.events, self.intel)[0]['indicator_ids'], [])

    def test_host_separation(self):
        self.events[2]['host'] = 'other'
        self.assertEqual(correlate(self.events, self.intel), [])

    def test_out_of_order(self):
        self.assertEqual(correlate(self.events[::-1], self.intel), correlate(self.events, self.intel))

    def test_invalid_ip(self):
        self.events[0]['source_ip'] = 'invalid'
        with self.assertRaises(ValueError):
            correlate(self.events, self.intel)

    def test_window_expiration(self):
        self.assertEqual(correlate(self.events, self.intel, window_seconds=30), [])

    def test_conflicting_duplicate(self):
        with self.assertRaises(ValueError):
            correlate(self.events + [dict(self.events[0], account='other')], self.intel)
