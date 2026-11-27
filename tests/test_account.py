from decimal import Decimal

import pytest

from bank.account import Account, InvalidAmount


def test_uus_konto_jaak_on_null():
    assert Account().balance == Decimal("0")


def test_sissemakse_suurendab_jaaki():
    account = Account(Decimal("10"))
    account.deposit(Decimal("2.50"))
    assert account.balance == Decimal("12.50")


@pytest.mark.parametrize("amount", [Decimal("0"), Decimal("-5")])
def test_mittepositiivne_sissemakse_annab_vea_ja_jaak_ei_muutu(amount):
    account = Account(Decimal("10"))
    with pytest.raises(InvalidAmount, match="Summa peab olema positiivne"):
        account.deposit(amount)
    assert account.balance == Decimal("10")
