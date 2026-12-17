import json
from pathlib import Path
from billing_service.models import Order

class JsonOrderRepository:
    def __init__(self, path: str | Path):
        self.path = Path(path)

    def save(self, order: Order) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        orders = self.list_all()
        orders.append(order.to_dict())
        with self.path.open("w", encoding="utf-8") as file:
            json.dump(orders, file, ensure_ascii=False, indent=2)

    def list_all(self) -> list[dict]:
        if not self.path.exists():
            return []
        with self.path.open("r", encoding="utf-8") as file:
            return json.load(file)
