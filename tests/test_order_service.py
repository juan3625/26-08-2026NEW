import pytest

from app.exceptions import DuplicateOrderError, InvalidCustomerNameError


@pytest.mark.positive
def test_create_valid_order_returns_order_dict(order_service, valid_order_data):
    # Arrange (fixtures) / Act
    order = order_service.create(valid_order_data)
    # Assert
    assert order["order_code"] == "ORD-001"
    assert order["status"] == "pending"


@pytest.mark.positive
def test_create_normalizes_customer_data(order_service, valid_order_data):
    order = order_service.create(valid_order_data)
    assert order["customer_name"] == "Ana Torres"
    assert order["product_code"] == "ABC123"
    assert order["shipping_zone"] == "local"


@pytest.mark.positive
def test_create_calculates_subtotal_discount_shipping_and_total(order_service, valid_order_data):
    order = order_service.create(valid_order_data)
    # subtotal = 20000 * 3 = 60000 (sin descuento) + envío local 8000
    assert order["subtotal"] == 60000
    assert order["discount"] == 0
    assert order["shipping_cost"] == 8000
    assert order["total"] == 68000


@pytest.mark.positive
def test_create_assigns_pending_status(order_service, valid_order_data):
    order = order_service.create(valid_order_data)
    assert order["status"] == "pending"


@pytest.mark.positive
def test_create_saves_exactly_one_order_in_repository(order_service, order_repository, valid_order_data):
    order_service.create(valid_order_data)
    assert len(order_repository.list_all()) == 1


@pytest.mark.negative
def test_create_duplicate_order_code_raises(order_service, valid_order_data):
    order_service.create(valid_order_data)
    with pytest.raises(DuplicateOrderError):
        order_service.create(valid_order_data)


@pytest.mark.negative
def test_create_duplicate_does_not_save_second_order(order_service, order_repository, valid_order_data):
    order_service.create(valid_order_data)
    try:
        order_service.create(valid_order_data)
    except DuplicateOrderError:
        pass
    assert len(order_repository.list_all()) == 1


@pytest.mark.negative
def test_create_invalid_data_does_not_store_order(order_service, order_repository, valid_order_data):
    invalid_data = dict(valid_order_data)
    invalid_data["customer_name"] = "Al"  # menor a 3 caracteres (RN-01)
    with pytest.raises(InvalidCustomerNameError):
        order_service.create(invalid_data)
    assert order_repository.list_all() == []


@pytest.mark.positive
def test_create_allows_two_distinct_orders_in_same_repository(order_service, order_repository, valid_order_data):
    order_service.create(valid_order_data)
    second_order = dict(valid_order_data)
    second_order["order_code"] = "ORD-002"
    order_service.create(second_order)
    assert len(order_repository.list_all()) == 2


@pytest.mark.positive
def test_new_repository_starts_empty(order_repository):
    """Verifica independencia: cada prueba recibe un repositorio propio,
    sin datos de pruebas anteriores."""
    assert order_repository.list_all() == []
