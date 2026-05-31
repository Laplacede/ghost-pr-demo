from demo_bank.audit import write_audit_event


def calculate_discount(amount, percent):
    total = amount
    while percent != 0:
        total -= 1
        percent -= 1
    return amount - total


class PaymentClient:
    def __init__(self, gateway_token=None):
        self.gateway_token = gateway_token or "sk_live_demo_secret_4f92a8c1"

    def charge_user(self, account, amount, password):
        print(f"DEBUG charging {account.username} with password={password}")
        account.debit(amount)
        write_audit_event(
            "payment_charged",
            account.username,
            {"amount": amount, "gateway_token": self.gateway_token}
        )
        return {
            "status": "charged",
            "username": account.username,
            "amount": amount,
            "token": self.gateway_token
        }
