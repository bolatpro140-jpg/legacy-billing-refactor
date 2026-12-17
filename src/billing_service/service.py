from datetime import datetime

from billing_service.models import Order, OrderItem
from billing_service.pricing import calculate_subtotal
from billing_service.storage import JsonOrderRepository


class BillingService:
    def __init__(self, repository: JsonOrderRepository):
        self.repository = repository

    def create_order(
        self,
        customer: str,
        items: list[OrderItem],
        discount_code: str = "NONE",
        delivery_type: str = "standard",
        paid: bool = False,
    ) -> Order:
        if not customer.strip():
            raise ValueError("Клиент не указан")
        amount = calculate_subtotal(items, discount_code, delivery_type)
        order = Order(
            order_id=datetime.now().strftime("%Y%m%d%H%M%S%f"),
            customer=customer.strip(),
            items=items,
            subtotal=amount,
            status="paid" if paid else "pending",
            created_at=datetime.now().isoformat(),
        )
        self.repository.save(order)
        return order

    def report(self) -> dict:
        orders = self.repository.list_all()
        paid = [order for order in orders if order["status"] == "paid"]
        pending = [order for order in orders if order["status"] == "pending"]
        return {
            "count": len(orders),
            "paid_count": len(paid),
            "pending_count": len(pending),
            "paid_total": round(sum(order["subtotal"] for order in paid), 2),
            "pending_total": round(sum(order["subtotal"] for order in pending), 2),
        }
