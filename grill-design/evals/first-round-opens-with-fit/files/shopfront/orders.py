from dataclasses import dataclass, field
from enum import Enum


class Status(Enum):
    PLACED = "placed"
    PICKED = "picked"
    SHIPPED = "shipped"
    DELIVERED = "delivered"


NEXT = {
    Status.PLACED: Status.PICKED,
    Status.PICKED: Status.SHIPPED,
    Status.SHIPPED: Status.DELIVERED,
}


@dataclass
class Order:
    id: int
    customer_id: int
    lines: list[tuple[str, int]]
    total_pence: int
    payment_id: str
    status: Status = Status.PLACED
    history: list[Status] = field(default_factory=lambda: [Status.PLACED])

    def advance(self) -> None:
        if self.status not in NEXT:
            raise ValueError(f"order {self.id} is already {self.status.value}")
        self.status = NEXT[self.status]
        self.history.append(self.status)


class OrderRepository:
    def __init__(self) -> None:
        self._orders: dict[int, Order] = {}

    def add(self, order: Order) -> None:
        self._orders[order.id] = order

    def get(self, order_id: int) -> Order:
        return self._orders[order_id]

    def for_customer(self, customer_id: int) -> list[Order]:
        return [o for o in self._orders.values() if o.customer_id == customer_id]
