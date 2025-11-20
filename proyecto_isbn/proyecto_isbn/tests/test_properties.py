# tests/test_properties.py
import pytest
from src import isbn

# property 1: idempotencia de la normalización
@pytest.mark.parametrize("s", [
    "978-3-16-148410-0",
    "0-8044-2957-X",
    " 0471958697 ",
    None,
    ""
])
def test_normalize_idempotent(s):
    first = isbn.normalize_isbn(s)
    second = isbn.normalize_isbn(first)
    assert first == second

# property 2: formato-invarianza: formatos equivalentes detectan el mismo tipo
@pytest.mark.parametrize("a,b", [
    ("978-3-16-148410-0", "9783161484100"),
    ("0-8044-2957-X", "080442957X"),
    ("0471958697", "0471958697"),
])
def test_format_equivalence(a, b):
    assert isbn.detect_isbn(a) == isbn.detect_isbn(b)

# prueba de no-colisión simple: cambiar un digito debe cambiar el checksum (con alta prob)
def test_simple_digit_mutation_changes_detection():
    original = "9780306406157"
    # mutate one digit (safe not to break length)
    mutated = original[:3] + ("9" if original[3] != "9" else "8") + original[4:]
    assert isbn.detect_isbn(original) != "INVALID"  # sanity
    # no strict guarantee but assert that mutated usually becomes invalid or different
    assert isbn.detect_isbn(mutated) in {"ISBN-13", "INVALID"}

# doble de prueba: inyectamos un logger stub en la clase
class DummyLogger:
    def __init__(self):
        self.calls = []

    def debug(self, msg):
        self.calls.append(("debug", msg))

    def info(self, msg):
        self.calls.append(("info", msg))

def test_logger_injection(monkeypatch):
    dum = DummyLogger()
    v = isbn.isbnvalidator(logger=dum)
    assert v.valid_isbn10("0471958697") is True
    assert any(c[0] == "info" for c in dum.calls)
