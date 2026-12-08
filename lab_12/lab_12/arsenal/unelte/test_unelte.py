import pytest
from arsenal.unelte.amprenta import Amprenta
from arsenal.unelte.codare import Codare
from arsenal.unelte.baza import Unealta


def test_amprenta_determinista():
    assert Amprenta("example.com").ruleaza() == "a379a6f6eeaf"


def test_codare_decodeaza():
    assert Codare("U2FsdXQ=").ruleaza() == "Salut"


def test_baza_cere_implementare():
    with pytest.raises(NotImplementedError):
        Unealta("x").ruleaza()
