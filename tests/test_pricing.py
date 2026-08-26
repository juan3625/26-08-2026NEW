import pytest

from app.pricing import (
    calculate_discount,
    calculate_order_total,
    calculate_shipping_cost,
    calculate_subtotal,
)


# ---------------------------------------------------------------------------
# RN-05: subtotal
# ---------------------------------------------------------------------------

@pytest.mark.positive
@pytest.mark.parametrize(
    "unit_price, quantity, expected_subtotal",
    [
        (10000, 1, 10000),
        (15000, 3, 45000),
        (2500, 20, 50000),
    ],
)
def test_calculate_subtotal_combinations(unit_price, quantity, expected_subtotal):
    assert calculate_subtotal(unit_price, quantity) == expected_subtotal


# ---------------------------------------------------------------------------
# RN-06: descuento por tramos
#   < 100000        -> 0%
#   [100000,500000) -> 10%
#   >= 500000        -> 15%
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "subtotal, expected_discount",
    [
        pytest.param(99999, 0, marks=pytest.mark.positive, id="below-first-tier"),
        pytest.param(100000, 10000, marks=pytest.mark.frontera, id="first-tier-boundary"),
        pytest.param(499999, 49999.9, marks=pytest.mark.positive, id="just-below-second-tier"),
        pytest.param(500000, 75000, marks=pytest.mark.frontera, id="second-tier-boundary"),
        pytest.param(600000, 90000, marks=pytest.mark.positive, id="above-second-tier"),
    ],
)
def test_calculate_discount_tiers(subtotal, expected_discount):
    assert calculate_discount(subtotal) == pytest.approx(expected_discount)


# ---------------------------------------------------------------------------
# RN-08: costo de envío por zona
# ---------------------------------------------------------------------------

@pytest.mark.positive
@pytest.mark.parametrize(
    "zone, expected_cost",
    [("local", 8000), ("regional", 15000), ("nacional", 25000)],
)
def test_calculate_shipping_cost_by_zone(zone, expected_cost):
    assert calculate_shipping_cost(zone, total_after_discount=1000) == expected_cost


@pytest.mark.negative
def test_calculate_shipping_cost_unknown_zone_raises():
    with pytest.raises(ValueError):
        calculate_shipping_cost("internacional", 1000)


# ---------------------------------------------------------------------------
# RN-09: envío gratis en el umbral de 700000
# ---------------------------------------------------------------------------

@pytest.mark.frontera
@pytest.mark.parametrize(
    "total_after_discount, expected_cost",
    [(699999, 8000), (700000, 0)],
    ids=["just-below-threshold", "exact-threshold"],
)
def test_calculate_shipping_free_boundary(total_after_discount, expected_cost):
    assert calculate_shipping_cost("local", total_after_discount) == expected_cost


# ---------------------------------------------------------------------------
# RN-05 + RN-06 + RN-08 + RN-09 + RN-10: pedidos completos
# ---------------------------------------------------------------------------

@pytest.mark.positive
def test_calculate_order_total_without_discount_or_free_shipping():
    # subtotal 20000, sin descuento, zona local -> envío 8000
    total = calculate_order_total(unit_price=10000, quantity=2, zone="local")
    assert total == 28000


@pytest.mark.positive
def test_calculate_order_total_with_ten_percent_discount():
    # subtotal 150000 -> descuento 10% = 15000, envío regional 15000
    total = calculate_order_total(unit_price=50000, quantity=3, zone="regional")
    assert total == 150000 - 15000 + 15000


@pytest.mark.positive
def test_calculate_order_total_with_free_shipping():
    # subtotal 850000 -> descuento 15% = 127500 -> total post-descuento 722500
    # (>= 700000) -> envío gratis
    total = calculate_order_total(unit_price=42500, quantity=20, zone="nacional")
    assert total == 722500
