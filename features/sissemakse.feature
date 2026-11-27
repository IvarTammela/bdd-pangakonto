Feature: Sissemakse
  Kontoomanikuna
  tahan kontole raha juurde panna,
  et mul oleks raha, mida kulutada.

  Scenario: Sissemakse suurendab jääki
    Given konto jääk on 0 €
    When teen sissemakse 50 €
    Then konto jääk on 50 €

  Scenario: Mitu sissemakset liidetakse kokku
    Given konto jääk on 10 €
    When teen sissemakse 2.50 €
    And teen sissemakse 7.50 €
    Then konto jääk on 20 €

  Scenario: Null- või negatiivne sissemakse annab vea
    Given konto jääk on 10 €
    When proovin teha sissemakse -5 €
    Then tuleb veateade "Summa peab olema positiivne"
    And konto jääk on endiselt 10 €
