"""enum.py - Lucrarea A: enumerare spre root (Grosu Bogdan, SI 262)

Citește capturile de pe o mașină Linux (SUID, sudo, cron), le așază în colecții
și scrie un raport JSON plus un rezumat pe categorii.

Rulare, din rădăcina depozitului:
    python -m arsenal.privesc.enum arsenal/privesc/start
    python -m arsenal.privesc.enum arsenal/privesc/start --json
"""
import argparse
import json
import os

# binare cunoscute ca "scăpări" (stil GTFOBins): cu bit SUID sau sudo dau root
GTFO = {"find", "vim.basic", "vim", "nmap", "cp", "bash",
        "less", "awk", "python3", "perl"}


def citeste_linii(cale):
    """Întoarce lista liniilor curate: fără spații la capete, fără goluri, fără comentarii (#)."""
    with open(cale, encoding="utf-8") as f:
        linii = [ln.strip() for ln in f]
    # lista păstrează ordinea și dublurile
    return [ln for ln in linii if ln and not ln.startswith("#")]


def nume(cale):
    """Întoarce numele fișierului: ce e după ultimul "/"."""
    return cale.rsplit("/", 1)[-1]


def suid_constatari(cale):
    """Listă de dicționare {cale, nume, risc}, sortată și fără dubluri."""
    cai = citeste_linii(cale)
    # set() scoate dublurile, sorted() dă ordinea
    return [
        {"cale": c, "nume": nume(c), "risc": "mare" if nume(c) in GTFO else "normal"}
        for c in sorted(set(cai))
    ]


def sudo_constatari(cale):
    """O linie 'user : drept' devine {user, drept, risc}; NOPASSWD = risc mare."""
    out = []
    for ln in citeste_linii(cale):
        if " : " not in ln:  # linie neașteptată: o sărim, nu oprim programul
            continue
        user, drept = ln.split(" : ", 1)  # despachetare în tuplu
        out.append({
            "user": user.strip(),
            "drept": drept.strip(),
            "risc": "mare" if "NOPASSWD" in drept else "normal",
        })
    return out


def cron_constatari(cale):
    """O linie de crontab: 5 câmpuri de program, apoi user și comandă."""
    out = []
    for ln in citeste_linii(cale):
        campuri = ln.split()
        if len(campuri) < 7:  # prea scurtă: nu e o sarcină completă
            continue
        user = campuri[5]
        comanda = " ".join(campuri[6:])
        out.append({"user": user, "comanda": comanda})
    return out


def enumereaza(d):
    """Grupează totul într-un singur raport: o cheie pe categorie, valoarea = lista ei."""
    return {
        "suid": suid_constatari(os.path.join(d, "suid.txt")),
        "sudo": sudo_constatari(os.path.join(d, "sudo.txt")),
        "cron": cron_constatari(os.path.join(d, "crontab.txt")),
    }


def main():
    p = argparse.ArgumentParser(description="Enumerare SUID/sudo/cron din capturi.")
    p.add_argument("capturi", help="folderul cu suid.txt, sudo.txt, crontab.txt")
    p.add_argument("--json", action="store_true", help="afișează raportul ca JSON")
    a = p.parse_args()

    try:
        raport = enumereaza(a.capturi)
    except FileNotFoundError as e:
        print("Nu găsesc fișierul:", e.filename)
        return

    if a.json:
        print(json.dumps(raport, indent=2, ensure_ascii=False))
        return

    for categorie, lista in raport.items():
        # .get: intrările de cron nu au cheia "risc"
        mari = [c for c in lista if c.get("risc") == "mare"]
        print(f"{categorie}: {len(lista)} gasite, {len(mari)} cu risc mare")

    # utilizatorii implicați = mulțimea userilor din sudo REUNITĂ cu cei din cron
    useri = {c["user"] for c in raport["sudo"]} | {c["user"] for c in raport["cron"]}
    print("utilizatori implicati:", ", ".join(sorted(useri)))

    # raportul se salvează lângă scriptul enum.py (arsenal/privesc/enum.json)
    cale_json = os.path.join(os.path.dirname(os.path.abspath(__file__)), "enum.json")
    with open(cale_json, "w", encoding="utf-8") as f:
        json.dump(raport, f, indent=2, ensure_ascii=False)
    print("Raport salvat in enum.json")


if __name__ == "__main__":
    main()
