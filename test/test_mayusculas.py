from src.duplicate_encoder import duplicate_encode
import pytest

@pytest.mark.mayusculas
def test_mayusculas_y_minusculas_mezcladas():
    assert duplicate_encode("Success") == ")())())"


@pytest.mark.mayusculas
def test_mayusculas_con_repeticion_en_otro_caso():
    assert duplicate_encode("AaBbC") == ")))(("


@pytest.mark.mayusculas
def test_mayusculas_una_sola_vez_en_distinto_caso():
    assert duplicate_encode("Python") == "(((((("