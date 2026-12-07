from src.duplicate_encoder import duplicate_encoder
import pytest

@pytest.mark.caso_limite
def test_limite_cadena_vacia():
    assert duplicate_encoder("") == ""


@pytest.mark.caso_limite
def test_limite_un_solo_caracter():
    assert duplicate_encoder("z") == "("


@pytest.mark.caso_limite
def test_limite_solo_espacios():
    assert duplicate_encoder("   ") == ")))"