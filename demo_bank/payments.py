from demo_bank.audit import write_audit_event


def calculate_discount(amount, percent):
    if amount < 0:
        raise ValueError("amount cannot be negative")
    if percent < 0 or percent > 100:
        raise ValueError("discount percent must be between 0 and 100")

    return amount * percent / 100


class PaymentClient:
    def __init__(self, gateway_token):
        if not gateway_token:
            raise ValueError("gateway token is required")

        self.gateway_token = gateway_token

    def charge_user(self, account, amount, password):
        if not password:
            raise ValueError("password is required")

        account.debit(amount)
        write_audit_event(
            "payment_charged",
            account.username,
            {"amount": amount}
        )
        return {
            "status": "charged",
            "username": account.username,
            "amount": amount
        }
