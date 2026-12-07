from src.duplicate_encoder import duplicate_encode
import pytest

@pytest.mark.caracteres_especiales
def test_especiales_parentesis_y_arroba():
    assert duplicate_encode("(( @") == "))(("


@pytest.mark.caracteres_especiales
def test_especiales_simbolos_repetidos():
    assert duplicate_encode("!@!#") == "()()"


@pytest.mark.caracteres_especiales
def test_especiales_puntuacion_y_letras():
    assert duplicate_encode("a.b.c!") == "()()(("