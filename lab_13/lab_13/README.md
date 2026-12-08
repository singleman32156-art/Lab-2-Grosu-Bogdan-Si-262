# Laboratorul 13 - with si pytest

Student: Grosu Bogdan, grupa SI-262

## Structura
- `arsenal/forensics/amprente.py` - unealta realizata la Lucrarea A.
- `arsenal/forensics/test_amprente.py` - cele trei teste pentru Lucrarea A.
- `arsenal/forensics/probe/` - cele patru probe folosite la scanare.
- `reparare/amprente.py` - unealta reparata la Lucrarea B.
- `reparare/test_amprente.py` - testele originale, nemodificate.
- `Raport_Lab_13_Grosu_Bogdan_SI-262.pdf` - raportul lucrarii.

## Rulare
Din radacina folderului `lab_13`:

```bash
python -m arsenal.forensics.amprente arsenal/forensics/probe
python -m pytest -q arsenal/forensics/test_amprente.py
```

Pentru Lucrarea B, testele se ruleaza din folderul `reparare`:

```bash
cd reparare
python -m pytest -q
```

## Observatie despre arhiva de start
Arhiva primita continea doar `arhiva.zip`, `imagine.png` si `note.txt`, desi fisa si testele cer patru tipuri de fisiere. Pentru a putea rula complet cerinta, a fost adaugata o proba PDF valida (`raport.pdf`) in ambele directoare `probe`. Cele trei fisiere primite au ramas nemodificate.
