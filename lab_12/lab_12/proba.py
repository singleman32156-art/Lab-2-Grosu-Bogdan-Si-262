# proba.py
from arsenal.unelte.amprenta import Amprenta
from arsenal.unelte.codare import Codare

for u in [Amprenta("U2FsdXQ="), Codare("U2FsdXQ=")]:
    print(u.nume, u.ruleaza())
