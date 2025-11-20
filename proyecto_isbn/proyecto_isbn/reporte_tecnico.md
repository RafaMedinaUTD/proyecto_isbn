# reporte_tecnico (resumen)

## 1. introducción
este reporte documenta diseño, pruebas y resultados del validador isbn implementado en
`src/isbn.py`. se integró una suite de pruebas con pytest y un workflow de github actions
que ejecuta tests y publica cobertura.

## 2. trazabilidad requisito → caso de prueba
- requisito: normalize_isbn limpia espacios y guiones → test: test_normalize_idempotent
- requisito: is_valid_isbn10 verifica posición de 'X' y checksum → tests en tests/test_isbn10.py
- requisito: is_valid_isbn13 verifica checksum 1/3 alternado → tests en tests/test_isbn13.py
- propiedades: idempotencia y formato-invarianza → tests/test_properties.py

## 3. resultados de pruebas
(ejecutar `pytest --cov=src` produce resultados; aquí incluya los números reales
obtenidos en su entorno y en CI)

- tests totales: (rellenar)
- tests pasados: (rellenar)
- coverage lines: (rellenar)
- coverage branches: (rellenar)

## 4. análisis de cobertura y gaps
- se cubrieron las ramas principales: dígitos puros, 'X' final, errores de longitud, caracteres ilegales.
- gap potencial: inputs con separadores no esperados distintos de espacio/guion (p.ej. puntos) no probados.
- justificacion: se priorizó las reglas del enunciado; se documentan gaps y cómo cerrarlos.

## 5. dobles y reproducibilidad
- se usó un dummy logger (stub) inyectado en isbnvalidator para verificar que las rutas
  que intentan informar al logger no afectan la lógica.
- reproducibilidad: pytest y coverage se ejecutan en github actions; htmlcov se publica como artifact.

## 6. conclusiones y mejoras futuras
- la implementación cumple las reglas solicitadas y la suite cubre particiones y propiedades.
- mejorar: añadir property-based testing (hypothesis), añadir casos con separadores extraños,
  y publicar badge de cobertura.

## anexos
- enlazar evidencias: artefacto htmlcov de github actions, logs de run, xml de cobertura.
