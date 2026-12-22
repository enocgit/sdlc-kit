import unittest

from shifts import daily_summary, export_shift


class Shifts(unittest.TestCase):
    def test_row(self):
        self.assertEqual(export_shift(31, 45), "31,45\n")

    def test_summary(self):
        self.assertEqual(daily_summary([30, 15]), "Minutes worked: 45")
