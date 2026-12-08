# arsenal/orchestrator.py
import argparse
import json
from arsenal.unelte.amprenta import Amprenta
from arsenal.unelte.codare import Codare
from arsenal.unelte.lungime import Lungime


def ruleaza_tot(tinta):
    unelte = [Amprenta(tinta), Codare(tinta), Lungime(tinta)]
    raport = {}
    for u in unelte:
        try:
            raport[u.nume] = u.ruleaza()
        except Exception as e:
            raport[u.nume] = f"eroare: {e}"
    return raport


def main():
    p = argparse.ArgumentParser(description="Porneste tot arsenalul pe o tinta")
    p.add_argument("tinta")
    a = p.parse_args()
    raport = ruleaza_tot(a.tinta)
    for nume, rezultat in raport.items():
        print(f"{nume}: {rezultat}")


if __name__ == "__main__":
    main()
