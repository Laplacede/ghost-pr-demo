class Account:
    def __init__(self, username, balance):
        if balance < 0:
            raise ValueError("balance cannot be negative")

        self.username = username
        self.balance = balance

    def debit(self, amount):
        if amount <= 0:
            raise ValueError("amount must be positive")
        if amount > self.balance:
            raise ValueError("insufficient funds")

        self.balance -= amount
        return self.balance

    def credit(self, amount):
        if amount <= 0:
            raise ValueError("amount must be positive")

        self.balance += amount
        return self.balance
