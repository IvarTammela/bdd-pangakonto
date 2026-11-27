"""Pangakonto domeeniloogika. Raha on Decimal, et vältida ujukomavigu (0.1 + 0.2 != 0.3)."""

from decimal import Decimal

ZERO = Decimal("0")


class AccountError(Exception):
    """Kõigi kontotehingu vigade ühine ülemklass: tehing jäeti tegemata, jääk ei muutunud."""


class InvalidAmount(AccountError):
    """Summa ei sobi tehinguks (null või negatiivne)."""


class InsufficientFunds(AccountError):
    """Väljamakse on suurem kui jääk."""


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

    def withdraw(self, amount: Decimal) -> None:
        _require_positive(amount)
        if amount > self._balance:
            raise InsufficientFunds("Saldo ei kata")
        self._balance -= amount

    def balance_text(self):
        text = f"{self._balance:,.2f}"
        text = text.replace(",", " ").replace(".", ",")
        return f"Jääk: {text} €"


def _require_positive(amount: Decimal) -> None:
    if amount <= ZERO:
        raise InvalidAmount("Summa peab olema positiivne")
