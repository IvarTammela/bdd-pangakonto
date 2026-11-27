"""Step definition'id: seovad Gherkini laused rakenduse avaliku API-ga (bank.Account)."""

from decimal import Decimal

import parse
from behave import given, register_type, then, when


@parse.with_pattern(r"-?\d+(?:[.,]\d+)?")
def parse_money(text):
    """Summa tekstist: "50", "2.50" või "2,50" -> Decimal."""
    return Decimal(text.replace(",", "."))


register_type(Money=parse_money)


@given("konto jääk on {amount:Money} €")
def step_konto_jaak(context, amount):
    raise NotImplementedError("STEP: konto jääk on X €")


@when("teen sissemakse {amount:Money} €")
def step_sissemakse(context, amount):
    raise NotImplementedError("STEP: teen sissemakse X €")


@when("proovin teha sissemakse {amount:Money} €")
def step_proovin_sissemakse(context, amount):
    raise NotImplementedError("STEP: proovin teha sissemakse X €")


@then("konto jääk on {amount:Money} €")
def step_jaak_on(context, amount):
    raise NotImplementedError("STEP: konto jääk on X €")


@then('tuleb veateade "{message}"')
def step_veateade(context, message):
    raise NotImplementedError("STEP: tuleb veateade")


@then("konto jääk on endiselt {amount:Money} €")
def step_jaak_endiselt(context, amount):
    raise NotImplementedError("STEP: konto jääk on endiselt X €")
