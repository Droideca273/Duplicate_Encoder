from src.duplicate_encoder import duplicate_encoder
import pytest

@pytest.mark.mayusculas
def test_mayusculas_y_minusculas_mezcladas():
    assert duplicate_encoder("Success") == ")())())"


@pytest.mark.mayusculas
def test_mayusculas_con_repeticion_en_otro_caso():
    assert duplicate_encoder("AaBbC") == "))))("


@pytest.mark.mayusculas
def test_mayusculas_una_sola_vez_en_distinto_caso():
    assert duplicate_encoder("Python") == "(((((("