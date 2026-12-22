import unittest

from reports import staff_report


class Reports(unittest.TestCase):
    def test_staff(self):
        self.assertEqual(staff_report(2), "Responses: 2")
