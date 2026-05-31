import unittest

from demo_bank.payments import calculate_discount


class PaymentTests(unittest.TestCase):
    def test_calculate_discount(self):
        self.assertEqual(calculate_discount(100, 15), 15)


if __name__ == "__main__":
    unittest.main()
