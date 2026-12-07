from src.duplicate_encoder import duplicate_encode
import pytest

@pytest.mark.caso_limite
def test_limite_cadena_vacia():
    assert duplicate_encode("") == ""


@pytest.mark.caso_limite
def test_limite_un_solo_caracter():
    assert duplicate_encode("z") == "("


@pytest.mark.caso_limite
def test_limite_solo_espacios():
    assert duplicate_encode("   ") == ")))"