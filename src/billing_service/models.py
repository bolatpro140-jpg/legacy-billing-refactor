from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class OrderItem:
    name: str
    price: float
    quantity: int


@dataclass
class Order:
    order_id: str
    customer: str
    items: list[OrderItem]
    subtotal: float
    status: str
    created_at: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.order_id,
            "customer": self.customer,
            "items": [{"name": i.name, "price": i.price, "qty": i.quantity} for i in self.items],
            "subtotal": self.subtotal,
            "status": self.status,
            "created_at": self.created_at,
        }
