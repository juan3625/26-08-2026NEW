import pytest

from app.exceptions import (
    InvalidCustomerNameError,
    InvalidProductCodeError,
    InvalidPriceError,
    InvalidQuantityError,
    InvalidShippingZoneError,
)
from app.validators import (
    validate_customer_name,
    validate_product_code,
    validate_quantity,
    validate_shipping_zone,
    validate_unit_price,
)


# ---------------------------------------------------------------------------
# RN-01: nombre del cliente
# ---------------------------------------------------------------------------

@pytest.mark.positive
def test_validate_customer_name_strips_surrounding_spaces():
    # Arrange
    raw_name = "   Camila Rios   "
    # Act
    result = validate_customer_name(raw_name)
    # Assert
    assert result == "Camila Rios"


@pytest.mark.frontera
@pytest.mark.positive
def test_validate_customer_name_accepts_exact_minimum_length():
    # Arrange
    raw_name = "Ana"  # exactamente 3 caracteres
    # Act
    result = validate_customer_name(raw_name)
    # Assert
    assert result == "Ana"


@pytest.mark.negative
def test_validate_customer_name_below_minimum_raises():
    # Arrange
    raw_name = "Al"
    # Act / Assert
    with pytest.raises(InvalidCustomerNameError):
        validate_customer_name(raw_name)


# ---------------------------------------------------------------------------
# RN-02: código de producto
# ---------------------------------------------------------------------------

@pytest.mark.positive
def test_validate_product_code_normalizes_to_uppercase():
    result = validate_product_code("abc123")
    assert result == "ABC123"


@pytest.mark.negative
def test_validate_product_code_too_short_raises():
    with pytest.raises(InvalidProductCodeError):
        validate_product_code("ab")


# ---------------------------------------------------------------------------
# RN-03: precio unitario
# ---------------------------------------------------------------------------

@pytest.mark.positive
def test_validate_unit_price_accepts_positive_value():
    assert validate_unit_price(15000) == 15000


@pytest.mark.negative
def test_validate_unit_price_zero_raises():
    with pytest.raises(InvalidPriceError):
        validate_unit_price(0)


@pytest.mark.negative
def test_validate_unit_price_negative_raises():
    with pytest.raises(InvalidPriceError):
        validate_unit_price(-500)


# ---------------------------------------------------------------------------
# RN-04: cantidad (parametrizada: agrupa escenarios con la misma estructura
# Arrange-Act-Assert para no repetir código)
# ---------------------------------------------------------------------------

@pytest.mark.positive
@pytest.mark.frontera
@pytest.mark.parametrize("quantity", [1, 20], ids=["min-boundary", "max-boundary"])
def test_validate_quantity_accepts_boundaries(quantity):
    assert validate_quantity(quantity) == quantity


@pytest.mark.negative
@pytest.mark.frontera
@pytest.mark.parametrize("quantity", [0, 21], ids=["below-min", "above-max"])
def test_validate_quantity_outside_boundaries_raises(quantity):
    with pytest.raises(InvalidQuantityError):
        validate_quantity(quantity)


# ---------------------------------------------------------------------------
# RN-07: zona de envío
# ---------------------------------------------------------------------------

@pytest.mark.positive
@pytest.mark.parametrize(
    "raw_zone, expected",
    [("LOCAL", "local"), ("Regional", "regional"), ("NACIONAL", "nacional")],
)
def test_validate_shipping_zone_normalizes_lowercase(raw_zone, expected):
    assert validate_shipping_zone(raw_zone) == expected


@pytest.mark.negative
def test_validate_shipping_zone_unknown_raises():
    with pytest.raises(InvalidShippingZoneError):
        validate_shipping_zone("internacional")
