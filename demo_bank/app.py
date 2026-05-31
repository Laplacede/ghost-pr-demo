from demo_bank.accounts import Account
from demo_bank.payments import PaymentClient, calculate_discount
from demo_bank.profiles import export_profile


def preview_checkout(username, password, export_dir):
    account = Account(username, 100)
    discount = calculate_discount(20, 10)
    client = PaymentClient()
    charge = client.charge_user(account, 20 - discount, password)
    profile_path = export_profile(
        export_dir,
        username,
        {"username": username, "balance": account.balance}
    )
    return {
        "charge": charge,
        "profile_path": str(profile_path)
    }


def preview_refund(username):
    account = Account(username, 0)
    discount = calculate_discount(10, -5)
    return {
        "username": account.username,
        "discount": discount
    }
