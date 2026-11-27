# Pangakonto – mini-rakendus BDD/TDD põhimõtetel

Grupp: TAK25, aine: Testjuhitud arendus. Valitud teema: **Variant B – pangakonto**
(sissemakse, väljamakse, jäägi küsimine, veateade kui saldo ei kata).

**Tööriistad:** Python 3.12 · [behave](https://behave.readthedocs.io/) (Gherkin/BDD) · pytest (unit-testid) · GitHub Actions (CI)

## Käivitamine

```
python -m venv .venv
.venv\Scripts\activate            # Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt

pytest -v                          # unit-testid (12)
behave                             # BDD stsenaariumid (10)
behave features/valjamakse.feature # üks kasutuslugu
behave -n "Saldo"                  # stsenaariumid, mille nimes on "Saldo"
```

Väliseid andmebaase pole: konto on mälus (`bank.Account`), nagu ülesanne lubab.

## Kasutuslood ja stsenaariumid

Iga kasutusloo jaoks on eraldi `.feature` fail, iga stsenaarium kasutab Given / When / Then.

| Fail | Kasutuslugu | Stsenaariumid |
|---|---|---|
| `features/sissemakse.feature` | Kontoomanikuna tahan kontole raha juurde panna | jääk suureneb; mitu sissemakset liidetakse; null/negatiivne summa → viga |
| `features/valjamakse.feature` | Kontoomanikuna tahan raha välja võtta, aga ainult nii palju kui on | jääk väheneb; kogu jäägi saab välja võtta; **„Saldo ei kata"** ja jääk ei muutu; negatiivne summa → viga |
| `features/jaak.feature` | Kontoomanikuna tahan näha jääki loetaval kujul | eesti vorming `1 234,50 €`; jääk pärast mitut tehingut; tühi konto |

Näide:

```gherkin
Scenario: Puuduvate vahenditega väljamakse annab vea
  Given konto jääk on 20 €
  When proovin välja võtta 30 €
  Then tuleb veateade "Saldo ei kata"
  And konto jääk on endiselt 20 €
```

## Kuidas testid on seotud

- **Step definition'id** (`features/steps/konto_steps.py`) kutsuvad ainult rakenduse avalikku API-t:
  `Account(...)`, `deposit()`, `withdraw()`, `balance`, `balance_text()`. Sisemisi detaile ei puututa.
- Summa loetakse Gherkinist kohandatud tüübiga `{amount:Money}` → `Decimal` (lubab `50`, `2.50`, `2,50`, `-5`).
- „Proovin …" sammud püüavad `AccountError`'i kinni ja `Then`-samm kontrollib veateadet ja et jääk ei muutunud.
- **Unit-testid** (`tests/test_account.py`) katavad loogika eraldi, sh piirjuhud (null, täpselt kogu jääk, miljon).
- `features/environment.py` nullib oleku enne iga stsenaariumi → stsenaariumid on üksteisest sõltumatud (pole flaky't:
  pole aega, juhuslikkust ega võrku).

## Tööprotsess (git log)

Iga kasutusloo jaoks samad sammud, igaüks eraldi commit'is:

1. `red(bdd): … kasutuslugu ja stsenaariumid` – `.feature` fail, behave kukub (undefined steps)
2. `red(bdd): … step definition'id ootel` – sammud olemas, aga `NotImplementedError`
3. `red: unit-testid …` – unit-test konkreetsele loogikale, kukub
4. `green: …` – minimaalne kood, unit ja BDD testid rohelised
5. `refactor: …` – koodi puhastus, testid jäävad roheliseks

```
git log --oneline --reverse
```

## Tehtud valikud

- **Decimal, mitte float**: `0.1 + 0.2` ei ole floatiga täpselt `0.3`; raha jaoks on see vale.
- **Jääk on ainult loetav** (`@property`): jääki saab muuta ainult `deposit`/`withdraw` kaudu, mis kontrollivad reegleid.
- **Ühine `AccountError`**: kõik tehinguvead tähendavad „tehingut ei tehtud, jääk ei muutunud".
- **Vorming eraldi moodulis** (`bank/money.py`): kuvamisloogika ei sega kontoreegleid.
- Gherkini märksõnad on inglise keeles (Given/When/Then), laused eesti keeles – nagu ülesande näidistes.

## CI

`.github/workflows/ci.yml` käivitab igal push'il `pytest -v` ja `behave`.
behave 1.3 lõpetab vigakoodiga ka siis, kui mõni samm on defineerimata, seega CI kukub ka puuduva sammu korral.

## Struktuur

```
src/bank/account.py        Account, AccountError, InvalidAmount, InsufficientFunds
src/bank/money.py          format_eur
features/*.feature         kasutuslood (Gherkin)
features/steps/            step definition'id
features/environment.py    behave'i häälestus
tests/test_account.py      unit-testid
```
