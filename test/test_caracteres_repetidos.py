from src.duplicate_encoder import duplicate_encode
import pytest

@pytest.mark.caracteres_repetidos
def test_repetidos_alternados():
    assert duplicate_encode("recede") == "()()()"


@pytest.mark.caracteres_repetidos
def test_repetidos_todos_iguales():
    assert duplicate_encode("aaaa") == "))))"


@pytest.mark.caracteres_repetidos
def test_repetidos_parciales():
    assert duplicate_encode("banana") == "()()()"