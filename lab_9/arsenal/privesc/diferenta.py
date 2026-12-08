"""diferenta.py - Lucrarea B: ce e nou față de un sistem curat (Grosu Bogdan, SI 262)

Compară fișierele SUID de azi cu o instalare curată, folosind diferența de mulțimi.

Rulare, din rădăcina depozitului:
    python -m arsenal.privesc.diferenta
"""
import os

from arsenal.privesc.enum import GTFO, citeste_linii, nume

# folderul start/ de lângă acest fișier, ca să meargă de oriunde
START = os.path.join(os.path.dirname(os.path.abspath(__file__)), "start")


def cai(fisier):
    """Întoarce MULȚIMEA căilor din fișier (dublurile dispar)."""
    return set(citeste_linii(fisier))


def main():
    baza = cai(os.path.join(START, "baza_suid.txt"))
    acum = cai(os.path.join(START, "suid.txt"))
    print("baza:", len(baza), " acum:", len(acum))

    # B2: ce e în "acum" dar nu în "bază" = SUID nou (un singur operator, fără buclă)
    noi = acum - baza
    print(len(noi), "SUID noi fata de sistemul curat")
    for c in sorted(noi):
        print(" ", c)

    # B3: fișă nume -> risc (dict comprehension) și filtrul periculoaselor (list comprehension cu if)
    risc = {nume(c): ("mare" if nume(c) in GTFO else "normal") for c in noi}
    periculoase = [c for c in sorted(noi) if nume(c) in GTFO]
    print("periculoase NOI:", periculoase)
    print("fisa de risc:", risc)


if __name__ == "__main__":
    main()
