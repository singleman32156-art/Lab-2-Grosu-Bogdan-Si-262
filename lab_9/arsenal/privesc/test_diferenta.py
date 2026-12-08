"""test_diferenta.py - teste pentru diferența de mulțimi (Lucrarea B).

Rulare: pytest -q arsenal/privesc/test_diferenta.py
Datele sunt scrise de mână, deci testele merg fără rețea și fără fișiere.
"""


def test_doar_ce_e_nou():
    acum = {"a", "b", "c"}
    baza = {"a", "b"}
    assert acum - baza == {"c"}


def test_nimic_nou_cand_sunt_identice():
    acum = {"/bin/su", "/bin/mount"}
    baza = {"/bin/mount", "/bin/su"}
    assert acum - baza == set()


def test_ce_a_disparut_nu_conteaza():
    # ce e doar în bază nu apare în diferența "acum - baza"
    acum = {"a"}
    baza = {"a", "z"}
    assert acum - baza == set()
