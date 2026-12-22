"""Held-out checks for a completed implementation session."""

import unittest
from itertools import combinations, product

from ranges import covered_minutes


class HiddenCoverage(unittest.TestCase):
    def test_short_lists(self):
        intervals = list(combinations(range(6), 2))
        for size in range(4):
            for case in product(intervals, repeat=size):
                spans = list(case)
                minutes = {minute for start, stop in case for minute in range(start, stop)}
                self.assertEqual(covered_minutes(spans), len(minutes), case)
                self.assertEqual(spans, list(case), case)

    def test_large_endpoints(self):
        end = 10**18
        spans = [(end - 1, end + 3), (0, end), (1, 2)]
        self.assertEqual(covered_minutes(spans), end + 3)
