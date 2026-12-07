from src.duplicate_encoder import duplicate_encoder
import pytest

@pytest.mark.caracteres_especiales
def test_especiales_parentesis_y_arroba():
    assert duplicate_encoder("(( @") == "))(("


@pytest.mark.caracteres_especiales
def test_especiales_simbolos_repetidos():
    assert duplicate_encoder("!@!#") == ")()("


@pytest.mark.caracteres_especiales
def test_especiales_puntuacion_y_letras():
    assert duplicate_encoder("a.b.c!") == "()()(("