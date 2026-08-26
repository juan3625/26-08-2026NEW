"""Excepciones de dominio del sistema Quality Orders.

Todas heredan de OrderError para que el código que consume el servicio
pueda capturar errores de negocio de forma genérica (except OrderError)
o específica (except InvalidQuantityError) según lo necesite.
"""


class OrderError(Exception):
    """Excepción base de todo el dominio de pedidos."""


class InvalidCustomerNameError(OrderError):
    """El nombre del cliente no cumple la RN-01 (mínimo 3 caracteres tras normalizar)."""


class InvalidProductCodeError(OrderError):
    """El código de producto no cumple la RN-02 (mínimo 3 caracteres tras normalizar)."""


class InvalidPriceError(OrderError):
    """El precio unitario no cumple la RN-03 (debe ser mayor que 0)."""


class InvalidQuantityError(OrderError):
    """La cantidad no cumple la RN-04 (debe estar entre 1 y 20, inclusive)."""


class InvalidShippingZoneError(OrderError):
    """La zona de envío no cumple la RN-07 (local, regional o nacional)."""


class DuplicateOrderError(OrderError):
    """El código de pedido ya existe en el repositorio (RN-11)."""
