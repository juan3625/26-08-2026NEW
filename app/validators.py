"""Validadores puros de las reglas de negocio de entrada.

Cada función recibe un dato crudo, lo normaliza si aplica y devuelve el
valor normalizado, o lanza la excepción de dominio correspondiente si el
dato no cumple la regla. No dependen de nada externo (ni repositorio, ni
otros validadores), por lo que se pueden probar de forma totalmente
aislada.
"""

from app.exceptions import (
    InvalidCustomerNameError,
    InvalidProductCodeError,
    InvalidPriceError,
    InvalidQuantityError,
    InvalidShippingZoneError,
)

MIN_CUSTOMER_NAME_LENGTH = 3
MIN_PRODUCT_CODE_LENGTH = 3
MIN_QUANTITY = 1
MAX_QUANTITY = 20
ALLOWED_SHIPPING_ZONES = {"local", "regional", "nacional"}


def validate_customer_name(customer_name: str) -> str:
    """RN-01: recorta espacios y exige mínimo 3 caracteres."""
    normalized = customer_name.strip()
    if len(normalized) < MIN_CUSTOMER_NAME_LENGTH:
        raise InvalidCustomerNameError(
            f"El nombre del cliente debe tener al menos "
            f"{MIN_CUSTOMER_NAME_LENGTH} caracteres."
        )
    return normalized


def validate_product_code(product_code: str) -> str:
    """RN-02: normaliza a mayúsculas y exige mínimo 3 caracteres."""
    normalized = product_code.strip().upper()
    if len(normalized) < MIN_PRODUCT_CODE_LENGTH:
        raise InvalidProductCodeError(
            f"El código de producto debe tener al menos "
            f"{MIN_PRODUCT_CODE_LENGTH} caracteres."
        )
    return normalized


def validate_unit_price(unit_price: float) -> float:
    """RN-03: el precio unitario debe ser mayor que 0."""
    if unit_price <= 0:
        raise InvalidPriceError("El precio unitario debe ser mayor que 0.")
    return unit_price


def validate_quantity(quantity: int) -> int:
    """RN-04: la cantidad debe estar entre 1 y 20, inclusive."""
    if quantity < MIN_QUANTITY or quantity > MAX_QUANTITY:
        raise InvalidQuantityError(
            f"La cantidad debe estar entre {MIN_QUANTITY} y "
            f"{MAX_QUANTITY} unidades."
        )
    return quantity


def validate_shipping_zone(zone: str) -> str:
    """RN-07: normaliza a minúsculas y exige que esté en el conjunto permitido."""
    normalized = zone.strip().lower()
    if normalized not in ALLOWED_SHIPPING_ZONES:
        raise InvalidShippingZoneError(
            f"La zona de envío '{zone}' no está permitida."
        )
    return normalized
