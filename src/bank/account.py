"""Pangakonto domeeniloogika. Raha on Decimal, et vältida ujukomavigu (0.1 + 0.2 != 0.3)."""

from decimal import Decimal

ZERO = Decimal("0")


class InvalidAmount(ValueError):
    """Summa ei sobi tehinguks (null või negatiivne)."""


class InsufficientFunds(Exception):
    pass


class Account:
    def __init__(self, balance: Decimal = ZERO):
        self._balance = Decimal(balance)

    @property
    def balance(self) -> Decimal:
        # Jääki saab lugeda, aga muuta ainult tehingute kaudu.
        return self._balance

    def deposit(self, amount: Decimal) -> None:
        _require_positive(amount)
        self._balance += amount

    def withdraw(self, amount):
        _require_positive(amount)
        if amount > self._balance:
            raise InsufficientFunds("Saldo ei kata")
        self._balance -= amount


def _require_positive(amount: Decimal) -> None:
    if amount <= ZERO:
        raise InvalidAmount("Summa peab olema positiivne")
