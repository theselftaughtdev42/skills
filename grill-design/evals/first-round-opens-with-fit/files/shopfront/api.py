from .orders import OrderRepository
from .warehouse import Warehouse

orders = OrderRepository()
warehouse = Warehouse(orders)


def get_order(customer_id: int, order_id: int) -> dict:
    order = orders.get(order_id)
    if order.customer_id != customer_id:
        raise PermissionError
    return {"id": order.id, "status": order.status.value}


def list_orders(customer_id: int) -> list[dict]:
    return [{"id": o.id, "status": o.status.value} for o in orders.for_customer(customer_id)]


def post_pick(order_id: int) -> None:
    warehouse.pick(order_id)


def post_ship(order_id: int) -> None:
    warehouse.ship(order_id)
