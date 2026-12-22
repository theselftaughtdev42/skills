from .orders import OrderRepository, Status


class Warehouse:
    def __init__(self, orders: OrderRepository) -> None:
        self.orders = orders

    def pick_queue(self) -> list[int]:
        return [o.id for o in self.orders._orders.values() if o.status is Status.PLACED]

    def pick(self, order_id: int) -> None:
        self.orders.get(order_id).advance()

    def ship(self, order_id: int) -> None:
        self.orders.get(order_id).advance()
