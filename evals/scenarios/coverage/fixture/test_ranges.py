import unittest

from ranges import covered_minutes


class Coverage(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(covered_minutes([]), 0)

    def test_overlap(self):
        self.assertEqual(covered_minutes([(5, 12), (1, 8)]), 11)
