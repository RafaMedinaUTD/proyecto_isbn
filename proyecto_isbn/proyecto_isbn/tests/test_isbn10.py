# tests/test_isbn10.py
import pytest
from src import isbn

# casos sugeridos en la actividad y algunos adicionales
valid_isbn10 = [
    "0-306-40615-2",
    "0471958697",
    "0306406152",
    "0-8044-2957-X",  # X final
    "080442957X",     # mismo sin separadores
]

invalid_isbn10 = [
    "030640615",      # longitud 9
    "03064061522",    # longitud 11
    "0-8044-2957-0",  # checksum incorrecto (was X)
    "0-8044-295X-7",  # X not final (illegal)
    "ABCDEFGHIJ",     # illegal chars
    "",               # empty
    None,             # none
]

@pytest.mark.parametrize("val", valid_isbn10)
def test_valid_isbn10(val):
    assert isbn.is_valid_isbn10(val) is True

@pytest.mark.parametrize("val", invalid_isbn10)
def test_invalid_isbn10(val):
    assert isbn.is_valid_isbn10(val) is False

def test_isbn10_edge_lengths():
    # frontera: 9,10,11
    assert isbn.is_valid_isbn10("123456789") is False
    # create a 10-digit checksum-valid example: 0471958697 (already in valid set)
    assert isbn.is_valid_isbn10("0471958697") is True
    assert isbn.is_valid_isbn10("12345678901") is False
