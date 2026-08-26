# Preguntas de reflexión final — Quality Orders

**18. ¿Qué diferencia hubo entre una prueba positiva, una negativa y una de frontera?**
Una prueba positiva confirma que un dato válido "normal" produce el resultado
esperado (ej. cantidad = 5). Una negativa confirma que un dato inválido es
rechazado con la excepción correcta (ej. cantidad = 0). Una de frontera prueba
el valor exacto donde cambia el comportamiento de la regla (ej. cantidad = 1
o 20, subtotal = 100000 o 500000, total = 700000): es la más valiosa porque
es donde suelen esconderse errores de comparación (`>` en vez de `>=`).

**19. ¿Cuál fue la regla de negocio más propensa a errores y por qué?**
RN-06 (descuento por tramos), porque tiene dos límites simultáneos (100000 y
500000) y tres tramos posibles. El defecto controlado introducido en la Fase
15 confirmó esto: cambiar un solo operador (`>=` por `>`) en el límite de
500000 rompió silenciosamente el tramo del 15 % sin afectar el resto del
sistema, y solo la prueba de frontera `second-tier-boundary` lo detectó.

**20. ¿Qué ventaja aportó `pytest.mark.parametrize`?**
Permitió probar múltiples combinaciones de entrada/salida (ej. las 5
combinaciones de descuento, las 3 zonas de envío) reutilizando la misma
lógica Arrange-Act-Assert, en vez de copiar y pegar una función de prueba
casi idéntica por cada valor. También hace explícitos los casos vía `id=...`,
lo que facilita leer el reporte de Pytest cuando algo falla.

**21. ¿Qué problema resolvieron las fixtures?**
Evitaron repetir la construcción de `InMemoryOrderRepository()`,
`OrderService(...)` y un diccionario de datos válidos en cada prueba. Además,
como Pytest ejecuta la fixture de nuevo por cada test que la solicita, cada
prueba recibe objetos y datos frescos, lo que garantiza independencia sin
tener que limpiar estado manualmente al final de cada prueba.

**22. ¿Cómo se comprobó que las pruebas eran independientes?**
De dos formas: (a) `test_new_repository_starts_empty` crea un repositorio
nuevo y verifica que está vacío, sin importar qué otras pruebas se hayan
ejecutado antes; y (b) toda la suite se ejecutó varias veces en distinto
orden/aislada por archivo (`pytest tests/test_order_service.py -v`) y el
resultado fue siempre el mismo, sin pruebas que dependieran de datos dejados
por otra.

**23. ¿Qué prueba detectó el defecto introducido deliberadamente?**
`tests/test_pricing.py::test_calculate_discount_tiers[second-tier-boundary]`,
el caso de frontera con subtotal = 500000. Con el defecto (`>` en vez de
`>=`), Pytest reportó `50000.0 != 75000 ± 0.075`, evidenciando de inmediato
qué tramo de la regla se rompió y con qué valor exacto.

**24. ¿Qué podría ocurrir si solo se probaran escenarios válidos?**
El sistema podría aceptar pedidos con precios negativos, cantidades fuera de
rango o zonas inexistentes sin que nadie lo note hasta que llegara a
producción (por ejemplo, integrado con la futura API FastAPI). También no se
detectarían errores de límites como el de la pregunta anterior, que son
silenciosos: el código sigue "funcionando", solo calcula mal en un punto
exacto.

**25. ¿Por qué este proyecto sigue siendo principalmente de pruebas unitarias y no de integración?**
Porque cada prueba ejercita una función o clase de forma aislada
(`validate_quantity`, `calculate_discount`, `OrderService.create`) usando
dobles simples como `InMemoryOrderRepository`, sin bases de datos reales, sin
red, sin FastAPI y sin ningún proceso externo. No se verifica cómo se integran
componentes reales entre sí (por ejemplo, un repositorio con Postgres real o
un endpoint HTTP real), que es lo que definiría una prueba de integración.
