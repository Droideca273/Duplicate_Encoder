from src.duplicate_encoder import duplicate_encoder
import pytest

@pytest.mark.caracteres_repetidos
def test_repetidos_alternados():
    assert duplicate_encoder("recede") == "()()()"


@pytest.mark.caracteres_repetidos
def test_repetidos_todos_iguales():
    assert duplicate_encoder("aaaa") == "))))"


@pytest.mark.caracteres_repetidos
def test_repetidos_parciales():
    assert duplicate_encoder("banana") == "()))))"