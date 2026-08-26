"""Repositorio en memoria, sin base de datos real.

Se usa un diccionario indexado por order_code para que exists_by_code
sea O(1) y para que la regla de duplicidad (RN-11) sea trivial de
verificar. Cada instancia es independiente: crear un
InMemoryOrderRepository() nuevo siempre arranca vacío, lo que es clave
para que las pruebas no se contaminen entre sí.
"""


class InMemoryOrderRepository:
    def __init__(self) -> None:
        self._orders: dict[str, dict] = {}

    def exists_by_code(self, order_code: str) -> bool:
        return order_code in self._orders

    def save(self, order: dict) -> dict:
        # Se guarda una copia para que si el llamador muta su diccionario
        # original después de guardar, no se corrompa el estado interno.
        self._orders[order["order_code"]] = dict(order)
        return dict(order)

    def list_all(self) -> list[dict]:
        return [dict(order) for order in self._orders.values()]
