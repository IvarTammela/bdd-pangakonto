"""Step definition'id: seovad Gherkini laused rakenduse avaliku API-ga (bank.Account)."""

from decimal import Decimal

import parse
from behave import given, register_type, then, when

from bank.account import Account, AccountError


@parse.with_pattern(r"-?\d+(?:[.,]\d+)?")
def parse_money(text):
    """Summa tekstist: "50", "2.50" või "2,50" -> Decimal."""
    return Decimal(text.replace(",", "."))


register_type(Money=parse_money)


def _try(context, operation, amount):
    """"Proovin ..." sammud: tehingu viga salvestatakse kontrollimiseks Then-sammus."""
    try:
        operation(amount)
    except AccountError as error:
        context.error = error


@given("konto jääk on {amount:Money} €")
def step_konto_jaak(context, amount):
    context.account = Account(amount)


@when("teen sissemakse {amount:Money} €")
def step_sissemakse(context, amount):
    context.account.deposit(amount)


@when("proovin teha sissemakse {amount:Money} €")
def step_proovin_sissemakse(context, amount):
    _try(context, context.account.deposit, amount)


@then("konto jääk on {amount:Money} €")
def step_jaak_on(context, amount):
    assert context.account.balance == amount, f"jääk on {context.account.balance}, oodati {amount}"


@then('tuleb veateade "{message}"')
def step_veateade(context, message):
    assert context.error is not None, "viga ei tekkinud"
    assert str(context.error) == message


@then("konto jääk on endiselt {amount:Money} €")
def step_jaak_endiselt(context, amount):
    assert context.account.balance == amount, f"jääk muutus: {context.account.balance}"


@when("võtan välja {amount:Money} €")
def step_valjamakse(context, amount):
    context.account.withdraw(amount)


@when("proovin välja võtta {amount:Money} €")
def step_proovin_valjamakse(context, amount):
    _try(context, context.account.withdraw, amount)


@when("küsin jääki")
def step_kusin_jaaki(context):
    context.message = context.account.balance_text()


@then('näen teadet "{text}"')
def step_naen_teadet(context, text):
    assert context.message == text, f"nähti {context.message!r}"
