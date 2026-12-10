import unittest
from automation.triage import correlate


def event(minute, account='test'):
    return {'timestamp': f'2026-01-01T10:{minute:02d}:00+00:00',
            'source_ip': '192.0.2.10', 'account': account, 'outcome': 'failure'}


class TriageTests(unittest.TestCase):
    def test_threshold(self):
        self.assertEqual(len(correlate([event(2), event(0), event(1)])), 1)

    def test_expiration(self):
        self.assertEqual(correlate([event(0), event(6), event(12)]), [])

    def test_account_separation(self):
        self.assertEqual(correlate([event(0), event(1), event(2, 'other')]), [])
