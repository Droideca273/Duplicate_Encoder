from src.duplicate_encoder import duplicate_encode
import pytest

@pytest.mark.caracteres_unicos
def test_unicos_basico():
    assert duplicate_encode("din") == "((("


@pytest.mark.caracteres_unicos
def test_unicos_alfanumerico():
    assert duplicate_encode("abc123") == "(((((("


@pytest.mark.caracteres_unicos
def test_unicos_con_espacio():
    assert duplicate_encode("a b c") == "((((("