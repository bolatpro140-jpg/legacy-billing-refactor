import pytest

from billing_service.models import OrderItem
from billing_service.pricing import calculate_subtotal


def test_regular_order_with_standard_delivery():
    assert calculate_subtotal([OrderItem("Чехол", 2000, 2)], "NONE", "standard") == 4500


def test_vip_discount():
    assert calculate_subtotal([OrderItem("Чехол", 10000, 1)], "VIP", "pickup") == 8000


def test_student_discount_and_courier():
    assert calculate_subtotal([OrderItem("Кабель", 2000, 2)], "STUDENT", "courier") == 4600


def test_empty_cart_rejected():
    with pytest.raises(ValueError, match="Корзина пуста"):
        calculate_subtotal([], "NONE", "standard")


def test_unknown_discount_rejected():
    with pytest.raises(ValueError, match="Неизвестный промокод"):
        calculate_subtotal([OrderItem("x", 1, 1)], "BAD", "pickup")


def test_unknown_delivery_rejected():
    with pytest.raises(ValueError, match="Неизвестный тип доставки"):
        calculate_subtotal([OrderItem("x", 1, 1)], "NONE", "teleport")


def test_negative_price_rejected():
    with pytest.raises(ValueError, match="Цена и количество"):
        calculate_subtotal([OrderItem("x", -1, 1)], "NONE", "pickup")


def test_zero_quantity_rejected():
    with pytest.raises(ValueError, match="Цена и количество"):
        calculate_subtotal([OrderItem("x", 10, 0)], "NONE", "pickup")


def test_blank_product_name_rejected():
    with pytest.raises(ValueError, match="Название товара"):
        calculate_subtotal([OrderItem(" ", 10, 1)], "NONE", "pickup")


def test_order_creation_and_report(tmp_path):
    from billing_service.service import BillingService
    from billing_service.storage import JsonOrderRepository

    service = BillingService(JsonOrderRepository(tmp_path / "orders.json"))
    service.create_order("Алия", [OrderItem("Книга", 1500, 1)], "NONE", "pickup", True)
    report = service.report()
    assert report["count"] == 1
    assert report["paid_count"] == 1
    assert report["paid_total"] == 1500


def test_blank_customer_rejected(tmp_path):
    from billing_service.service import BillingService
    from billing_service.storage import JsonOrderRepository

    service = BillingService(JsonOrderRepository(tmp_path / "orders.json"))
    with pytest.raises(ValueError, match="Клиент не указан"):
        service.create_order(" ", [OrderItem("Книга", 1, 1)])


def test_multiple_products_total():
    items = [
        OrderItem("Чехол", 2000, 2),
        OrderItem("Кабель", 1000, 3),
    ]
    assert calculate_subtotal(items, "NONE", "pickup") == 7000


def test_welcome_discount():
    items = [OrderItem("Книга", 10000, 1)]
    assert calculate_subtotal(items, "WELCOME", "pickup") == 9500


def test_express_delivery_fee():
    items = [OrderItem("Мышь", 3000, 1)]
    assert calculate_subtotal(items, "NONE", "express") == 4500


def test_fractional_price_rounding():
    items = [OrderItem("Товар", 10.555, 1)]
    assert calculate_subtotal(items, "NONE", "pickup") == 10.55
