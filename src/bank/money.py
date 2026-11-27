"""Rahasumma kuvamine eesti vormingus: tuhandete eraldaja tühik, kümnendmärk koma."""

from decimal import ROUND_HALF_UP, Decimal

CENT = Decimal("0.01")


def format_eur(amount: Decimal) -> str:
    rounded = amount.quantize(CENT, rounding=ROUND_HALF_UP)
    # Pythoni vorming annab "1,234.50"; vahetame eraldajad eesti omade vastu.
    english = f"{rounded:,.2f}"
    return english.replace(",", " ").replace(".", ",") + " €"
