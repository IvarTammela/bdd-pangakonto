Feature: Väljamakse
  Kontoomanikuna
  tahan kontolt raha välja võtta,
  aga ainult nii palju, kui kontol on.

  Scenario: Väljamakse vähendab jääki
    Given konto jääk on 50 €
    When võtan välja 20 €
    Then konto jääk on 30 €

  Scenario: Kogu jäägi saab välja võtta
    Given konto jääk on 20 €
    When võtan välja 20 €
    Then konto jääk on 0 €

  Scenario: Puuduvate vahenditega väljamakse annab vea
    Given konto jääk on 20 €
    When proovin välja võtta 30 €
    Then tuleb veateade "Saldo ei kata"
    And konto jääk on endiselt 20 €

  Scenario: Negatiivne väljamakse annab vea
    Given konto jääk on 20 €
    When proovin välja võtta -5 €
    Then tuleb veateade "Summa peab olema positiivne"
    And konto jääk on endiselt 20 €
