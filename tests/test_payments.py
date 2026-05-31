import unittest

from demo_bank.payments import calculate_discount


class PaymentTests(unittest.TestCase):
    def test_calculate_discount(self):
        self.assertEqual(calculate_discount(100, 15), 15)

    def test_calculate_discount_rejects_negative_percent(self):
        with self.assertRaises(ValueError):
            calculate_discount(100, -1)


if __name__ == "__main__":
    unittest.main()
