from decimal import Decimal


class InvalidAmount(Exception):
    pass


class Account:
    def __init__(self, balance=Decimal("0")):
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise InvalidAmount("Summa peab olema positiivne")
        self.balance += amount
