# arsenal/unelte/codare.py
import base64
from arsenal.unelte.baza import Unealta


class Codare(Unealta):
    nume = "codare"

    def ruleaza(self):
        return base64.b64decode(self.tinta).decode()


if __name__ == "__main__":
    print(Codare("U2FsdXQ=").ruleaza())
