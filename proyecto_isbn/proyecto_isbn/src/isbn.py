# src/isbn.py
"""módulo para normalizar y validar isbn-10 y isbn-13.

incluye:
- funciones puras: normalize_isbn, is_valid_isbn10, is_valid_isbn13, detect_isbn
- clase isbnvalidator que envuelve las mismas operaciones y permite inyectar un logger
"""

from typing import Optional


def normalize_isbn(s: Optional[str]) -> str:
    """elimina espacios y guiones; convierte a mayúsculas; valida caracteres.
    devuelve cadena vacía si la entrada es None o está vacía después de normalizar.
    nota: 'x' se acepta pero se convierte a 'X' para ISBN-10 si está al final.
    """
    if s is None:
        return ""
    s = str(s).strip()
    if not s:
        return ""
    # quitar espacios y guiones
    cleaned = "".join(ch for ch in s if ch not in (" ", "\t", "\n", "-"))
    cleaned = cleaned.upper()
    return cleaned


def _only_digits_except_final_x(s: str) -> bool:
    """true si todos son dígitos excepto que el último puede ser 'X'."""
    if not s:
        return False
    if s[-1] == "X":
        return s[:-1].isdigit() if len(s) > 1 else False
    return s.isdigit()


def is_valid_isbn10(s: Optional[str]) -> bool:
    """verifica la regla de isbn-10:
    - longitud 10
    - dígitos en posiciones 0..8, último dígito o 'X'
    - suma ponderada 10..1 % 11 == 0
    """
    s_norm = normalize_isbn(s)
    if len(s_norm) != 10:
        return False
    if not _only_digits_except_final_x(s_norm):
        return False

    total = 0
    for i, ch in enumerate(s_norm):
        weight = 10 - i
        if ch == "X":
            val = 10
        else:
            val = ord(ch) - ord("0")
        total += weight * val
    return total % 11 == 0


def is_valid_isbn13(s: Optional[str]) -> bool:
    """verifica la regla de isbn-13:
    - longitud 13
    - todos dígitos
    - suma ponderada alterna 1,3 -> sum % 10 == 0
    """
    s_norm = normalize_isbn(s)
    if len(s_norm) != 13:
        return False
    if not s_norm.isdigit():
        return False

    total = 0
    for i, ch in enumerate(s_norm):
        val = ord(ch) - ord("0")
        weight = 1 if (i % 2 == 0) else 3
        total += weight * val
    return total % 10 == 0


def detect_isbn(s: Optional[str]) -> str:
    """normaliza y detecta tipo: 'ISBN-10', 'ISBN-13' o 'INVALID'"""
    s_norm = normalize_isbn(s)
    if is_valid_isbn10(s_norm):
        return "ISBN-10"
    if is_valid_isbn13(s_norm):
        return "ISBN-13"
    return "INVALID"


class isbnvalidator:
    """clase envoltorio que permite inyectar un logger (o cualquier colaborador).
    el logger se espera que tenga métodos .info/.debug/.warning (opcional).
    todos los métodos son puros salvo el uso opcional del logger para informar.
    """

    def __init__(self, logger: Optional[object] = None):
        self.logger = logger

    def normalize(self, s: Optional[str]) -> str:
        out = normalize_isbn(s)
        if self.logger:
            try:
                self.logger.debug(f"normalize -> '{out}'")
            except Exception:
                # logger no fiable no rompe la funcion
                pass
        return out

    def valid_isbn10(self, s: Optional[str]) -> bool:
        out = is_valid_isbn10(s)
        if self.logger:
            try:
                self.logger.info(f"is_valid_isbn10('{s}') -> {out}")
            except Exception:
                pass
        return out

    def valid_isbn13(self, s: Optional[str]) -> bool:
        out = is_valid_isbn13(s)
        if self.logger:
            try:
                self.logger.info(f"is_valid_isbn13('{s}') -> {out}")
            except Exception:
                pass
        return out

    def detect(self, s: Optional[str]) -> str:
        out = detect_isbn(s)
        if self.logger:
            try:
                self.logger.info(f"detect('{s}') -> {out}")
            except Exception:
                pass
        return out
