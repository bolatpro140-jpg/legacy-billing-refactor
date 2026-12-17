from billing_service.models import OrderItem

DISCOUNTS = {"STUDENT": 0.10, "VIP": 0.20, "WELCOME": 0.05, "NONE": 0.0}
DELIVERY_FEES = {"standard": 500.0, "express": 1500.0, "pickup": 0.0, "courier": 1000.0}


def calculate_subtotal(items: list[OrderItem], discount_code: str, delivery_type: str) -> float:
    if not items:
        raise ValueError("Корзина пуста")
    if discount_code not in DISCOUNTS:
        raise ValueError("Неизвестный промокод")
    if delivery_type not in DELIVERY_FEES:
        raise ValueError("Неизвестный тип доставки")
    for item in items:
        if not item.name.strip():
            raise ValueError("Название товара не указано")
        if item.price < 0 or item.quantity < 1:
            raise ValueError("Цена и количество должны быть корректными")
    subtotal = sum(item.price * item.quantity for item in items)
    subtotal *= 1 - DISCOUNTS[discount_code]
    subtotal += DELIVERY_FEES[delivery_type]
    return round(subtotal, 2)
