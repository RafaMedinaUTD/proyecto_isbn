# proyecto_isbn

implementación y suite de pruebas para un validador de isbn (isbn-10 / isbn-13).

## estructura
├─ src/
│ └─ isbn.py
├─ tests/
│ ├─ test_isbn10.py
│ ├─ test_isbn13.py
│ └─ test_properties.py
├─ .github/workflows/ci.yml
├─ README.md
├─ plan_pruebas.md
├─ reporte_tecnico.md
└─ evidencias.json
## cómo ejecutar localmente
recomendado: crear un entorno virtual y usar python 3.8+.

```bash
python -m venv .venv
source .venv/bin/activate       # linux / mac
.venv\Scripts\activate          # windows
pip install -U pip
pip install pytest pytest-cov
pytest --cov=src --cov-report=term
