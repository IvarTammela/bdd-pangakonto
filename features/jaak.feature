Feature: Jäägi küsimine
  Kontoomanikuna
  tahan näha oma konto jääki loetaval kujul,
  et teada, palju raha mul on.

  Scenario: Jääk kuvatakse eesti vormingus
    Given konto jääk on 1234.5 €
    When küsin jääki
    Then näen teadet "Jääk: 1 234,50 €"

  Scenario: Jääk pärast mitut tehingut
    Given konto jääk on 0 €
    When teen sissemakse 100 €
    And võtan välja 30.25 €
    And küsin jääki
    Then näen teadet "Jääk: 69,75 €"

  Scenario: Tühja konto jääk
    Given konto jääk on 0 €
    When küsin jääki
    Then näen teadet "Jääk: 0,00 €"
