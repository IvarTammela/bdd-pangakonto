from decimal import Decimal

import pytest

from bank.account import Account, InsufficientFunds, InvalidAmount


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


def test_valjamakse_vahendab_jaaki():
    account = Account(Decimal("50"))
    account.withdraw(Decimal("20"))
    assert account.balance == Decimal("30")


def test_kogu_jaagi_valjavotmine_jatab_nulli():
    account = Account(Decimal("20"))
    account.withdraw(Decimal("20"))
    assert account.balance == Decimal("0")


def test_jaaki_uletav_valjamakse_annab_vea_ja_jaak_ei_muutu():
    account = Account(Decimal("20"))
    with pytest.raises(InsufficientFunds, match="Saldo ei kata"):
        account.withdraw(Decimal("30"))
    assert account.balance == Decimal("20")


def test_negatiivne_valjamakse_annab_vea():
    account = Account(Decimal("20"))
    with pytest.raises(InvalidAmount):
        account.withdraw(Decimal("-5"))
    assert account.balance == Decimal("20")
