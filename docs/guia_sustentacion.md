# Guía de sustentación — Quality Orders

Preparada para las 4 etapas que describió el instructor. Practica en voz alta
la Etapa 1 (tiene límite de tiempo); el resto son referencia para responder
con seguridad.

---

## ETAPA 1 — Presentación del proyecto (máx. 1 minuto)

### Guion sugerido (léelo un par de veces, no lo memorices palabra por palabra)

> "Este proyecto prueba la lógica de negocio de un sistema de gestión de
> pedidos llamado Quality Orders. El problema que resuelve es garantizar que
> antes de conectar este componente a una API real, las reglas de negocio
> funcionen correctamente: validación de datos del cliente y del producto,
> límites de cantidad, cálculo de subtotal, descuento por tramos, costo de
> envío según la zona, envío gratis a partir de cierto monto, y que no se
> dupliquen pedidos.
>
> El código está dividido en dos carpetas: `app/`, que es el código de
> producción — la lógica real del negocio — y `tests/`, que es el código de
> pruebas, que llama a las funciones de `app/` y verifica que su
> comportamiento sea el esperado. Dentro de `app/` están los validadores, los
> cálculos de precios, el repositorio en memoria y el servicio que coordina
> todo.
>
> La suite tiene 43 casos de prueba, incluyendo pruebas positivas (datos
> válidos), negativas (datos inválidos que deben lanzar una excepción) y de
> frontera (los valores límite exactos de cada regla, como cantidad = 20 o
> subtotal = 500000), que son las más importantes porque ahí es donde
> normalmente se esconden los errores."

Esto cubre los 7 puntos del checklist: problema → reglas de negocio →
componentes probados → producción vs. pruebas → carpeta `app/` → carpeta
`tests/` → tipos de prueba. Practícalo cronometrado, sobra tiempo para
respirar.

---

## MAPA DE UBICACIONES — "¿Dónde está...?"

| Te preguntan por... | Está en... |
|---|---|
| Las excepciones de dominio | `app/exceptions.py` (34 líneas) |
| Las reglas RN-01, 02, 03, 04, 07 (validación) | `app/validators.py` (71 líneas) |
| Las reglas RN-05, 06, 08, 09, 10 (cálculos) | `app/pricing.py` (63 líneas) |
| El almacenamiento en memoria / RN-11 | `app/repositories.py` (25 líneas) |
| La coordinación de todo el flujo / RN-12 | `app/order_service.py` (61 líneas) |
| Las fixtures compartidas | `tests/conftest.py` (34 líneas) |
| Pruebas de RN-01, 02, 03, 04, 07 | `tests/test_validators.py` |
| Pruebas de RN-05, 06, 08, 09, 10 | `tests/test_pricing.py` |
| Pruebas de todo el flujo junto (RN-11, RN-12 incluidas) | `tests/test_order_service.py` |
| La configuración de Pytest (carpetas, prefijos, markers) | `pyproject.toml` |
| Qué librerías instalar | `requirements-dev.txt` |
| Qué no se sube a Git | `.gitignore` |
| La matriz de 43 casos trazados a cada RN | `docs/matriz_casos_prueba.md` |
| Las respuestas a las preguntas de reflexión | `docs/reflexion_final.md` |
| La prueba del defecto controlado (Fase 15) | `docs/evidencias/01, 02, 03...txt` |
| El README con todo resumido | `README.md` |

---

## ETAPA 2 — Preguntas conceptuales (con respuestas cortas)

**¿Qué es Arrange-Act-Assert?**
Un patrón para estructurar una prueba en 3 momentos: *Arrange* prepara los
datos/objetos necesarios, *Act* ejecuta la función que se está probando, y
*Assert* verifica que el resultado sea el esperado. Se ve explícito en
comentarios en algunas pruebas de `test_validators.py` y `test_order_service.py`
(ej. `test_validate_customer_name_strips_surrounding_spaces`), y de forma
implícita en el resto (dos líneas de código por prueba en `test_pricing.py`
ya "son" arrange+act+assert aunque no lleven el comentario).

**¿Qué es una fixture y para qué sirve?**
Una función decorada con `@pytest.fixture` que prepara datos u objetos
reutilizables para las pruebas. Pytest la vuelve a ejecutar cada vez que una
prueba la pide como parámetro, así que cada prueba recibe un objeto "fresco"
y no hay estado compartido entre pruebas. Las tres fixtures del proyecto
están en `tests/conftest.py`: `order_repository`, `order_service` (que
depende de `order_repository` — una fixture puede depender de otra) y
`valid_order_data`.

**¿Qué es `pytest.mark.parametrize` y qué problema resuelve?**
Un decorador que permite ejecutar la misma función de prueba varias veces
con diferentes combinaciones de entrada/salida, evitando copiar y pegar
pruebas casi idénticas. Ejemplo real: `test_calculate_discount_tiers` en
`test_pricing.py` corre 5 veces con distintos subtotales usando una sola
definición de función.

**¿Qué es `pytest.raises` y cuándo se usa?**
Un *context manager* (`with pytest.raises(ExcepcionX):`) que verifica que el
código dentro de ese bloque efectivamente lance esa excepción; si no la
lanza, la prueba falla. Se usa en las 9 pruebas negativas del proyecto, por
ejemplo `test_validate_unit_price_zero_raises`.

**¿Qué significa que las pruebas sean independientes?**
Que el resultado de una prueba no depende de si otra prueba se ejecutó antes,
ni en qué orden. Se logra porque cada prueba recibe (vía fixture) un
repositorio y datos nuevos. Se puede *demostrar* corriendo
`pytest tests/test_order_service.py -v` solo, o con `pytest -p no:randomly`
si tuvieras un plugin de orden aleatorio — con este proyecto simplemente
correr un archivo a la vez y ver que da el mismo resultado ya es evidencia.

**Diferencia entre prueba unitaria y de integración.**
La unitaria prueba una función o clase aislada, con dependencias simuladas o
en memoria (como `InMemoryOrderRepository`). La de integración prueba cómo
interactúan componentes reales entre sí (una base de datos real, una API
real). Este proyecto es 100% unitario: no hay red, no hay base de datos, no
hay FastAPI.

**¿Por qué separar `validators.py` de `pricing.py` de `order_service.py` en
vez de poner todo en una sola función?**
Porque cada función pequeña se puede probar de forma aislada. Si una prueba
de `order_service` fallara y todo estuviera en una sola función gigante, no
sabrías si el error está en la validación, en el cálculo o en el guardado.
Con la separación, si falla `test_calculate_discount_tiers`, sabes
inmediatamente que el problema es el descuento, no el envío ni la
validación.

**¿Qué es una prueba de frontera y por qué son importantes?**
Prueba el valor límite exacto donde el comportamiento de una regla cambia
(ej. cantidad = 20 es válida, 21 no; subtotal = 500000 ya tiene 15% de
descuento). Son importantes porque los errores de programación más comunes
son de "un valor de más o de menos" (`>` vs `>=`), y solo una prueba en el
límite exacto los detecta — una prueba con un valor "cómodo" como cantidad=5
nunca lo haría.

**¿Qué pasaría si dos pruebas comparten el mismo repositorio (sin fixture)?**
El estado de una prueba (pedidos guardados) contaminaría a la siguiente. Por
ejemplo, si `test_create_saves_exactly_one_order_in_repository` corriera
después de otra prueba que ya guardó un pedido en el mismo repositorio sin
limpiar, la aserción `len(...) == 1` podría fallar por una razón que no
tiene nada que ver con el código bajo prueba, sino con el orden de
ejecución. Por eso `order_repository` es una fixture que crea una instancia
nueva cada vez.

---

## ETAPA 3 — Reconocimiento y explicación del código (archivo por archivo)

### `app/exceptions.py`
```python
class OrderError(Exception):
    """Excepción base de todo el dominio de pedidos."""

class InvalidQuantityError(OrderError):
    """La cantidad no cumple la RN-04..."""
```
Todas las excepciones heredan de `OrderError`. Esto permite capturar errores
de forma genérica (`except OrderError`) si a alguien solo le interesa saber
"algo de negocio falló", o de forma específica (`except InvalidQuantityError`)
si necesita distinguir el tipo exacto de error — como hacemos en las pruebas.

### `app/validators.py`
Cinco funciones puras (sin dependencias externas). Ejemplo, RN-04:
```python
def validate_quantity(quantity: int) -> int:
    if quantity < MIN_QUANTITY or quantity > MAX_QUANTITY:
        raise InvalidQuantityError(...)
    return quantity
```
Nota el patrón repetido en las 5 funciones: reciben un dato crudo, si no
cumple la regla lanzan la excepción específica, si cumple devuelven el dato
**normalizado** (recortado de espacios, en mayúsculas o minúsculas según
corresponda). `MIN_QUANTITY`, `MAX_QUANTITY`, `ALLOWED_SHIPPING_ZONES`, etc.
son constantes al inicio del archivo — así, si el negocio cambia el límite
de cantidad a 30, se cambia en un solo lugar.

### `app/pricing.py`
Cuatro funciones de cálculo, cada una con una sola responsabilidad:
```python
def calculate_discount(subtotal: float) -> float:
    if subtotal >= DISCOUNT_TIER_2_MIN:      # 500000
        rate = DISCOUNT_RATE_TIER_2          # 15%
    elif subtotal >= DISCOUNT_TIER_1_MIN:    # 100000
        rate = DISCOUNT_RATE_TIER_1          # 10%
    else:
        rate = 0.0
    return subtotal * rate
```
Este es el punto donde se introdujo el defecto controlado (cambiando el
primer `>=` por `>`). `calculate_order_total` es una función que **combina**
las otras tres (subtotal → descuento → envío) para dar el total; existe para
poder probar el flujo completo con una sola llamada, además de probar cada
pieza por separado.

### `app/repositories.py`
```python
class InMemoryOrderRepository:
    def __init__(self) -> None:
        self._orders: dict[str, dict] = {}

    def exists_by_code(self, order_code: str) -> bool:
        return order_code in self._orders
```
Usa un diccionario indexado por `order_code` en vez de una lista, para que
verificar duplicados (RN-11) sea instantáneo (`in` sobre un dict es O(1)) en
vez de recorrer toda la lista comparando uno por uno. `save` y `list_all`
devuelven **copias** (`dict(order)`) para que si alguien modifica el
diccionario después de guardarlo, no corrompa lo que está almacenado
internamente.

### `app/order_service.py`
El "orquestador". Si te preguntan "¿por qué existe esta clase si ya
tenemos validators y pricing?", la respuesta es: alguien tiene que llamar a
los validadores, luego revisar duplicados, luego llamar a los cálculos en el
orden correcto, y luego guardar — `OrderService.create()` es ese "alguien".
El orden importa y está numerado en los comentarios del método:
1. Validar todo primero (falla rápido, sin tocar el repositorio ni hacer cálculos si algo está mal).
2. Verificar duplicado.
3–6. Calcular subtotal → descuento → envío → total.
7. Armar el diccionario del pedido con `status: "pending"` (RN-12).
8. Guardar y devolver.

### `tests/conftest.py`
Archivo especial: Pytest lo detecta automáticamente (no hace falta
importarlo) y todo lo que define ahí queda disponible para cualquier prueba
dentro de la carpeta `tests/`.

### `tests/test_validators.py`, `test_pricing.py`, `test_order_service.py`
Mismo patrón en los tres: se importa lo que se va a probar desde `app/`, y
cada función `test_...` prueba **un solo comportamiento**. Fíjate en los
nombres: son largos y descriptivos a propósito
(`test_validate_quantity_outside_boundaries_raises`, no `test_1`) — si el
reporte de Pytest muestra ese nombre en rojo, ya sabes qué se rompió sin leer
el código.

---

## ETAPA 4 — Ejecución real de las pruebas

Ten la terminal lista, dentro de la carpeta `quality-orders/` con el
entorno virtual activado. Comandos que probablemente te pidan correr, y qué
decir de cada uno:

```bash
python -m pytest
```
→ "Corre toda la suite en modo silencioso, solo muestra puntos por cada
prueba que pasa y un resumen al final."

```bash
python -m pytest -v
```
→ "Modo detallado (`verbose`): muestra el nombre completo de cada prueba y
si pasó o falló, uno por línea."

```bash
python -m pytest tests/test_pricing.py -v
```
→ "Corre solo un archivo — útil si estoy trabajando en un módulo específico
y no quiero esperar a que corra todo."

```bash
python -m pytest -k discount -v
```
→ "El flag `-k` filtra pruebas cuyo nombre contenga esa palabra, sin
importar en qué archivo estén. Aquí correría solo las pruebas relacionadas
con descuento."

```bash
python -m pytest -m frontera -v
```
→ "Filtra por marcador personalizado. Los marcadores `positive`, `negative`
y `frontera` los definí y registré en `pyproject.toml`; con `-m frontera`
veo solo las pruebas de valores límite."

```bash
python -m pytest --lf
```
→ "`--lf` = *last failed*. Si en la ejecución anterior algo falló, esto
corre solo esas pruebas, para iterar rápido mientras arreglo el código."

**Si te piden reproducir el defecto controlado en vivo:**
1. Abre `app/pricing.py`, línea con `if subtotal >= DISCOUNT_TIER_2_MIN:`.
2. Cámbiala temporalmente a `>`.
3. Corre `python -m pytest -v` — muéstrales que falla exactamente
   `test_calculate_discount_tiers[second-tier-boundary]` con
   `Obtained: 50000.0` vs `Expected: 75000`.
4. Deshaz el cambio (`Ctrl+Z` o vuelve a poner `>=`).
5. Corre de nuevo `python -m pytest -v` — 43 passed.

Esto demuestra en vivo exactamente lo que documentaste en
`docs/evidencias/`.

PARAMETRIZACIONES

## Parametrizaciones — Quality Orders

| Archivo | Línea | Función | Qué prueba |
|---|---|---|---|
| `tests/test_validators.py` | 97 | `test_validate_quantity_accepts_boundaries` | Cantidad 1 y 20 (frontera positiva) |
| `tests/test_validators.py` | 104 | `test_validate_quantity_outside_boundaries_raises` | Cantidad 0 y 21 (frontera negativa) |
| `tests/test_validators.py` | 115 | `test_validate_shipping_zone_normalizes_lowercase` | Zonas LOCAL/Regional/NACIONAL |
| `tests/test_pricing.py` | 16 | `test_calculate_subtotal_combinations` | 3 combinaciones precio×cantidad |
| `tests/test_pricing.py` | 35 | `test_calculate_discount_tiers` | Los 5 tramos de descuento |
| `tests/test_pricing.py` | 54 | `test_calculate_shipping_cost_by_zone` | Costo por zona |
| `tests/test_pricing.py` | 73 | `test_calculate_shipping_free_boundary` | Frontera de envío gratis (699999 / 700000) |

Qué son

pytest.mark.parametrize es un decorador que le dice a Pytest: "corre esta misma función de prueba varias veces, cada vez con datos de entrada distintos". En vez de escribir 5 funciones casi idénticas que solo cambian el número que le pasas, escribes una función y una lista de valores — Pytest genera automáticamente un caso de prueba por cada valor de la lista.

python
@pytest.mark.parametrize("quantity", [1, 20])
def test_validate_quantity_accepts_boundaries(quantity):
    assert validate_quantity(quantity) == quantity

Esto cuenta como 2 casos de prueba para Pytest (quantity=1 y quantity=20), aunque solo escribiste una función.

Para qué sirven
Evitan duplicar código. Sin parametrizar, tendrías que copiar y pegar la misma estructura Arrange-Act-Assert una vez por cada valor que quieras probar.
Hacen visibles todos los escenarios de un vistazo — en vez de adivinar qué valores se probaron leyendo el cuerpo de 5 funciones distintas, los ves todos juntos en la lista del decorador.
Si algo falla, Pytest te dice exactamente cuál escenario (por ejemplo test_calculate_discount_tiers[second-tier-boundary]), no solo "la función falló" — eso ahorra tiempo depurando.
Son ideales para probar justo los casos de frontera de una regla (varios límites con la misma lógica de comprobación).

Para qué sirve

La parametrización sirve para probar varios escenarios distintos con una sola función de prueba, en vez de escribir una función casi idéntica por cada caso. Le pasas a Pytest una lista de valores de entrada (y opcionalmente el resultado esperado de cada uno), y Pytest ejecuta la misma función una vez por cada valor de la lista, como si fueran pruebas separadas.

Tres razones concretas por las que se usa:

Menos código repetido. Sin parametrizar, para probar que la cantidad 1, 20, 0 y 21 se comportan distinto tendrías que copiar y pegar la misma estructura Arrange-Act-Assert 4 veces.
Los escenarios quedan visibles de un vistazo, agrupados en la lista del decorador, en vez de escondidos dentro de 4 funciones distintas.
Si algo falla, Pytest te dice exactamente cuál valor falló — por ejemplo test_validate_quantity_accepts_boundaries[max-boundary] — en vez de solo decir "la prueba falló" y tener que adivinar con qué dato.
Ejemplo real de cada proyecto

Quality Orders — probar los 5 tramos de descuento con una sola función (tests/test_pricing.py, línea 35):

python
@pytest.mark.parametrize(
    "subtotal, expected_discount",
    [
        pytest.param(99999, 0, id="below-first-tier"),
        pytest.param(100000, 10000, id="first-tier-boundary"),
        pytest.param(500000, 75000, id="second-tier-boundary"),
        # ...
    ],
)
def test_calculate_discount_tiers(subtotal, expected_discount):
    assert calculate_discount(subtotal) == pytest.approx(expected_discount)