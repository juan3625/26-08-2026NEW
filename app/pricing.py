"""Cálculos numéricos del pedido.

Cada regla vive en su propia función pequeña para que una prueba que
falla señale exactamente qué cálculo se rompió, sin tener que "adivinar"
dentro de una función gigante que hace todo junto.
"""

SHIPPING_COSTS = {
    "local": 8000,
    "regional": 15000,
    "nacional": 25000,
}

FREE_SHIPPING_THRESHOLD = 700000

DISCOUNT_TIER_1_MIN = 100000  # inclusive -> 10%
DISCOUNT_TIER_2_MIN = 500000  # inclusive -> 15%
DISCOUNT_RATE_TIER_1 = 0.10
DISCOUNT_RATE_TIER_2 = 0.15


def calculate_subtotal(unit_price: float, quantity: int) -> float:
    """RN-05: subtotal = precio_unitario * cantidad."""
    return unit_price * quantity


def calculate_discount(subtotal: float) -> float:
    """RN-06: descuento por tramos de subtotal.

    < 100000        -> 0%
    [100000, 500000) -> 10%
    >= 500000        -> 15%
    """
    if subtotal >= DISCOUNT_TIER_2_MIN:
        rate = DISCOUNT_RATE_TIER_2
    elif subtotal >= DISCOUNT_TIER_1_MIN:
        rate = DISCOUNT_RATE_TIER_1
    else:
        rate = 0.0
    return subtotal * rate


def calculate_shipping_cost(zone: str, total_after_discount: float) -> float:
    """RN-08 + RN-09: tarifa fija por zona, gratis si el total post-descuento
    es mayor o igual a 700000."""
    if zone not in SHIPPING_COSTS:
        raise ValueError(f"Zona de envío desconocida: {zone}")
    if total_after_discount >= FREE_SHIPPING_THRESHOLD:
        return 0
    return SHIPPING_COSTS[zone]


def calculate_order_total(unit_price: float, quantity: int, zone: str) -> float:
    """RN-10: total = subtotal - descuento + costo_envio.

    Combina las funciones anteriores; se prueba tanto de forma
    independiente como a través de OrderService.
    """
    subtotal = calculate_subtotal(unit_price, quantity)
    discount = calculate_discount(subtotal)
    total_after_discount = subtotal - discount
    shipping_cost = calculate_shipping_cost(zone, total_after_discount)
    return total_after_discount + shipping_cost
