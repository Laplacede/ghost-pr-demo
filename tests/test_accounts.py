import unittest

from demo_bank.accounts import Account


class AccountTests(unittest.TestCase):
    def test_debit_updates_balance(self):
        account = Account("alice", 10)

        self.assertEqual(account.debit(4), 6)


if __name__ == "__main__":
    unittest.main()
