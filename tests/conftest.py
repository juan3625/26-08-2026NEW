import pytest

from app.order_service import OrderService
from app.repositories import InMemoryOrderRepository


@pytest.fixture
def order_repository():
    """Repositorio limpio: cada prueba recibe una instancia nueva y vacía,
    por lo que ninguna prueba puede filtrar estado a otra."""
    return InMemoryOrderRepository()


@pytest.fixture
def order_service(order_repository):
    """Servicio construido sobre el repositorio de la fixture anterior,
    para que ambos apunten al mismo almacenamiento dentro de una prueba."""
    return OrderService(order_repository)


@pytest.fixture
def valid_order_data():
    """Diccionario de datos crudos que cumple todas las reglas de negocio.
    Se devuelve un dict nuevo en cada prueba (Pytest ejecuta la fixture por
    cada test que la solicita), así que mutarlo en una prueba no afecta a
    las demás."""
    return {
        "order_code": "ORD-001",
        "customer_name": "  Ana Torres  ",
        "product_code": "abc123",
        "unit_price": 20000,
        "quantity": 3,
        "shipping_zone": "LOCAL",
    }
