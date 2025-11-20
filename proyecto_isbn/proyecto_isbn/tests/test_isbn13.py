# tests/test_isbn13.py
import pytest
from src import isbn

valid_isbn13 = [
    "9780306406157",
    "978-3-16-148410-0",
    "9783161484100",
]

invalid_isbn13 = [
    "978030640615",    # longitud 12
    "97803064061579",  # longitud 14
    "9780306406158",   # checksum incorrecto
    "978-3-16-148410-X", # illegal char
    "", None
]

@pytest.mark.parametrize("val", valid_isbn13)
def test_valid_isbn13(val):
    assert isbn.is_valid_isbn13(val) is True

@pytest.mark.parametrize("val", invalid_isbn13)
def test_invalid_isbn13(val):
    assert isbn.is_valid_isbn13(val) is False

def test_isbn13_edge_lengths():
    assert isbn.is_valid_isbn13("123456789012") is False
    assert isbn.is_valid_isbn13("1234567890123") is False
    # known valid example
    assert isbn.is_valid_isbn13("9780306406157") is True
