"""Servicio de dominio que coordina el flujo completo de creación de un pedido.

No conoce HTTP, FastAPI ni bases de datos reales: solo depende de un
"repository" que cumpla la interfaz mínima usada aquí
(exists_by_code / save), lo que permite inyectar el repositorio en
memoria durante las pruebas.
"""

from app.exceptions import DuplicateOrderError
from app.pricing import calculate_discount, calculate_shipping_cost, calculate_subtotal
from app.validators import (
    validate_customer_name,
    validate_product_code,
    validate_quantity,
    validate_shipping_zone,
    validate_unit_price,
)


class OrderService:
    def __init__(self, repository) -> None:
        self.repository = repository

    def create(self, data: dict) -> dict:
        # 1. Validar y normalizar datos (falla rápido si algo es inválido,
        #    antes de tocar el repositorio o hacer cálculos).
        customer_name = validate_customer_name(data["customer_name"])
        product_code = validate_product_code(data["product_code"])
        unit_price = validate_unit_price(data["unit_price"])
        quantity = validate_quantity(data["quantity"])
        zone = validate_shipping_zone(data["shipping_zone"])
        order_code = data["order_code"]

        # 2. Verificar que order_code no exista (RN-11).
        if self.repository.exists_by_code(order_code):
            raise DuplicateOrderError(f"El pedido '{order_code}' ya existe.")

        # 3-6. Calcular subtotal, descuento, envío y total.
        subtotal = calculate_subtotal(unit_price, quantity)
        discount = calculate_discount(subtotal)
        total_after_discount = subtotal - discount
        shipping_cost = calculate_shipping_cost(zone, total_after_discount)
        total = total_after_discount + shipping_cost

        # 7. Construir el pedido con estado "pending" (RN-12).
        order = {
            "order_code": order_code,
            "customer_name": customer_name,
            "product_code": product_code,
            "unit_price": unit_price,
            "quantity": quantity,
            "shipping_zone": zone,
            "subtotal": subtotal,
            "discount": discount,
            "shipping_cost": shipping_cost,
            "total": total,
            "status": "pending",
        }

        # 8. Guardar y retornar el pedido.
        return self.repository.save(order)
