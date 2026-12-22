import unittest

from cards import employee_card


class Cards(unittest.TestCase):
    def test_employee(self):
        self.assertEqual(employee_card([20, 25]), "2 shifts, 45 min")
