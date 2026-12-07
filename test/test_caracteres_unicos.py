from src.duplicate_encoder import duplicate_encoder
import pytest

@pytest.mark.caracteres_unicos
def test_unicos_basico():
    assert duplicate_encoder("din") == "((("


@pytest.mark.caracteres_unicos
def test_unicos_alfanumerico():
    assert duplicate_encoder("abc123") == "(((((("