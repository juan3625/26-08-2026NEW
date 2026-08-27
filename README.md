# Quality Orders

Componente interno de gestión de pedidos, construido y verificado con una
suite de pruebas unitarias en Pytest, como paso previo a integrarlo con una
futura API FastAPI. Todo el proyecto funciona en memoria: **no** usa base de
datos, HTTP ni servicios externos.

## Objetivo de las pruebas

Garantizar que las 12 reglas de negocio del sistema (normalización de datos,
límites de cantidad, tramos de descuento, tarifas de envío y su
gratuidad, duplicidad y estado inicial del pedido) se cumplen exactamente,
incluyendo sus valores límite, antes de exponer esta lógica a través de una
API real.

## Reglas de negocio implementadas

| ID | Regla |
|----|-------|
| RN-01 | Nombre del cliente: recorta espacios, mínimo 3 caracteres |
| RN-02 | Código de producto: normaliza a mayúsculas, mínimo 3 caracteres |
| RN-03 | Precio unitario > 0 |
| RN-04 | Cantidad entre 1 y 20, inclusive |
| RN-05 | Subtotal = precio_unitario × cantidad |
| RN-06 | Descuento: 0 % (<100000), 10 % ([100000,500000)), 15 % (≥500000) |
| RN-07 | Zona de envío: `local`, `regional`, `nacional` (normalizada a minúsculas) |
| RN-08 | Costo de envío fijo por zona: 8000 / 15000 / 25000 |
| RN-09 | Envío gratis si el total post-descuento ≥ 700000 |
| RN-10 | Total = subtotal − descuento + costo_envio |
| RN-11 | No se permiten dos pedidos con el mismo `order_code` |
| RN-12 | Todo pedido creado inicia en estado `pending` |

## Requisitos

- Python 3.10+
- Pytest (ver `requirements-dev.txt`)

## Instalación

```bash
python -m venv .venv
source .venv/Scripts/activate 
pip install -r requirements-dev.txt
```

## Ejecutar la suite

```bash
python -m pytest              # ejecución estándar
python -m pytest -v           # modo detallado, un caso por línea
python -m pytest tests/test_validators.py -v
python -m pytest tests/test_pricing.py -v
python -m pytest tests/test_order_service.py -v
python -m pytest -m positive  # solo casos positivos
python -m pytest -m negative  # solo casos negativos
python -m pytest -m frontera  # solo casos de frontera
python -m pytest -k discount -v
python -m pytest --lf         # solo repite las últimas pruebas que fallaron
python -m pytest tests/test_validators.py::test_validate_unit_price_accepts_positive_value #ejemplo prueba unitaria
```

## Estructura del proyecto

```
quality-orders/
├── app/
│   ├── exceptions.py       # Jerarquía de excepciones de dominio
│   ├── validators.py       # RN-01, RN-02, RN-03, RN-04, RN-07
│   ├── pricing.py          # RN-05, RN-06, RN-08, RN-09, RN-10
│   ├── repositories.py     # Repositorio en memoria (RN-11)
│   └── order_service.py    # Coordinador: valida, calcula, guarda (RN-12)
├── tests/
│   ├── conftest.py         # Fixtures compartidas
│   ├── test_validators.py
│   ├── test_pricing.py
│   └── test_order_service.py
├── docs/
│   ├── matriz_casos_prueba.md
│   ├── reflexion_final.md
│   └── evidencias/          # Evidencias de ejecución (Fase 15)
├── pyproject.toml
├── requirements-dev.txt
└── .gitignore
```

## Resumen de la suite (verificado con `pytest --collect-only`)

| Métrica | Cantidad |
|---|---|
| Casos totales ejecutados | 43 |
| Pruebas positivas | 28 |
| Pruebas negativas | 11 |
| Casos de frontera | 9 |
| Funciones con `pytest.raises` | 9 |
| Funciones parametrizadas | 7 (20 escenarios en total) |
| Fixtures compartidas | 3 (`order_repository`, `order_service`, `valid_order_data`) |

## Fixtures y parametrización

Las fixtures en `conftest.py` evitan repetir la construcción de un
repositorio, un servicio y un diccionario de datos válidos en cada prueba, y
garantizan independencia: cada prueba que las solicita recibe instancias
nuevas. `pytest.mark.parametrize` se usó para cubrir varias combinaciones de
entrada/salida (tramos de descuento, cantidades límite, zonas de envío) sin
duplicar la estructura Arrange-Act-Assert; se usó `pytest.param(..., id=...)`
para que el reporte de Pytest identifique claramente cada escenario.

También se definieron marcadores personalizados (`positive`, `negative`,
`frontera`, registrados en `pyproject.toml`) que permiten filtrar la suite
por tipo de caso, por ejemplo `pytest -m frontera`.

## Defecto controlado detectado (Fase 15)

Se introdujo temporalmente un defecto en `app/pricing.py::calculate_discount`,
cambiando el operador del límite superior de descuento de `>=` a `>`
(RN-06, límite de 500000). Al ejecutar la suite, el fallo fue detectado de
inmediato por la prueba de frontera
`test_calculate_discount_tiers[second-tier-boundary]`, que esperaba un
descuento de 75000 y obtuvo 50000. El detalle completo está en
`docs/evidencias/`:

- `01_ejecucion_exitosa_antes_del_defecto.txt` — 43 passed
- `02_defecto_controlado_detectado.txt` — 1 failed, 42 passed (defecto detectado)
- `03_ejecucion_exitosa_despues_de_restaurar.txt` — 43 passed (defecto revertido)

El defecto fue revertido antes de la entrega final; el repositorio no
conserva ningún código con el error.

Ver también `docs/matriz_casos_prueba.md` (trazabilidad regla → caso) y
`docs/reflexion_final.md` (preguntas de reflexión).
