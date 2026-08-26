# Matriz de casos de prueba — Quality Orders

Trazabilidad entre reglas de negocio (RN) y los 43 casos ejecutados por
Pytest (`python -m pytest --collect-only -q`). "Tipo" indica si el caso
es Positivo, Negativo o de Frontera (algunos casos frontera válidos se
cuentan además como positivos).

| ID | Regla | Tipo | Prueba / escenario | Resultado esperado |
|----|-------|------|---------------------|---------------------|
| CP-01 | RN-01 | Positiva | `test_validate_customer_name_strips_surrounding_spaces` | Nombre normalizado sin espacios |
| CP-02 | RN-01 | Frontera/Positiva | `..._accepts_exact_minimum_length` (3 chars) | Aceptado |
| CP-03 | RN-01 | Negativa | `..._below_minimum_raises` (2 chars) | `InvalidCustomerNameError` |
| CP-04 | RN-02 | Positiva | `..._normalizes_to_uppercase` | Código en mayúsculas |
| CP-05 | RN-02 | Negativa | `..._too_short_raises` | `InvalidProductCodeError` |
| CP-06 | RN-03 | Positiva | `..._accepts_positive_value` | Precio aceptado |
| CP-07 | RN-03 | Negativa | `..._zero_raises` | `InvalidPriceError` |
| CP-08 | RN-03 | Negativa | `..._negative_raises` | `InvalidPriceError` |
| CP-09 | RN-04 | Frontera/Positiva | `..._accepts_boundaries[min-boundary]` (1) | Aceptada |
| CP-10 | RN-04 | Frontera/Positiva | `..._accepts_boundaries[max-boundary]` (20) | Aceptada |
| CP-11 | RN-04 | Frontera/Negativa | `..._outside_boundaries_raises[below-min]` (0) | `InvalidQuantityError` |
| CP-12 | RN-04 | Frontera/Negativa | `..._outside_boundaries_raises[above-max]` (21) | `InvalidQuantityError` |
| CP-13 | RN-07 | Positiva | `..._normalizes_lowercase[LOCAL]` | `local` |
| CP-14 | RN-07 | Positiva | `..._normalizes_lowercase[Regional]` | `regional` |
| CP-15 | RN-07 | Positiva | `..._normalizes_lowercase[NACIONAL]` | `nacional` |
| CP-16 | RN-07 | Negativa | `..._unknown_raises` (`internacional`) | `InvalidShippingZoneError` |
| CP-17 | RN-05 | Positiva | `test_calculate_subtotal_combinations[10000-1-10000]` | 10000 |
| CP-18 | RN-05 | Positiva | `..._combinations[15000-3-45000]` | 45000 |
| CP-19 | RN-05 | Positiva | `..._combinations[2500-20-50000]` | 50000 |
| CP-20 | RN-06 | Positiva | `test_calculate_discount_tiers[below-first-tier]` (99999) | 0 |
| CP-21 | RN-06 | Frontera | `..._tiers[first-tier-boundary]` (100000) | 10000 (10 %) |
| CP-22 | RN-06 | Positiva | `..._tiers[just-below-second-tier]` (499999) | 49999.9 |
| CP-23 | RN-06 | Frontera | `..._tiers[second-tier-boundary]` (500000) | 75000 (15 %) |
| CP-24 | RN-06 | Positiva | `..._tiers[above-second-tier]` (600000) | 90000 |
| CP-25 | RN-08 | Positiva | `test_calculate_shipping_cost_by_zone[local-8000]` | 8000 |
| CP-26 | RN-08 | Positiva | `..._by_zone[regional-15000]` | 15000 |
| CP-27 | RN-08 | Positiva | `..._by_zone[nacional-25000]` | 25000 |
| CP-28 | RN-08 | Negativa | `..._unknown_zone_raises` | `ValueError` |
| CP-29 | RN-09 | Frontera | `test_calculate_shipping_free_boundary[just-below-threshold]` (699999) | Cobra envío |
| CP-30 | RN-09 | Frontera | `..._free_boundary[exact-threshold]` (700000) | Envío gratis (0) |
| CP-31 | RN-05/06/08/10 | Positiva | `test_calculate_order_total_without_discount_or_free_shipping` | 28000 |
| CP-32 | RN-06/10 | Positiva | `..._with_ten_percent_discount` | 150000 |
| CP-33 | RN-06/09/10 | Positiva | `..._with_free_shipping` | 722500 |
| CP-34 | RN-01/02/07/12 | Positiva | `test_create_valid_order_returns_order_dict` | `status = pending` |
| CP-35 | RN-01/02/07 | Positiva | `test_create_normalizes_customer_data` | Datos normalizados |
| CP-36 | RN-05/06/08/10 | Positiva | `..._calculates_subtotal_discount_shipping_and_total` | Total 68000 |
| CP-37 | RN-12 | Positiva | `test_create_assigns_pending_status` | `pending` |
| CP-38 | — | Positiva | `test_create_saves_exactly_one_order_in_repository` | 1 pedido guardado |
| CP-39 | RN-11 | Negativa | `test_create_duplicate_order_code_raises` | `DuplicateOrderError` |
| CP-40 | RN-11 | Negativa | `..._duplicate_does_not_save_second_order` | Repositorio sigue con 1 pedido |
| CP-41 | RN-01 (vía servicio) | Negativa | `..._invalid_data_does_not_store_order` | Excepción + repositorio vacío |
| CP-42 | RN-11 | Positiva | `..._allows_two_distinct_orders_in_same_repository` | 2 pedidos guardados |
| CP-43 | — | Positiva | `test_new_repository_starts_empty` | Independencia entre pruebas |

**Totales reales (verificados con `pytest --collect-only -m <marker>`):**
Total de casos: 43 · Positivos: 28 · Negativos: 11 · Frontera: 9.
