# arsenal/unelte/lungime.py
from arsenal.unelte.baza import Unealta


class Lungime(Unealta):
    nume = "lungime"

    def ruleaza(self):
        return len(self.tinta)
