from billing_service.models import OrderItem
from billing_service.service import BillingService
from billing_service.storage import JsonOrderRepository


def main() -> None:
    service = BillingService(JsonOrderRepository("data/orders.json"))
    customer = input("Имя клиента: ")
    name = input("Товар: ")
    try:
        price = float(input("Цена: "))
        quantity = int(input("Количество: "))
        code = input("Промокод (STUDENT/VIP/WELCOME/NONE): ").upper()
        delivery = input("Доставка (standard/express/pickup/courier): ").lower()
        paid = input("Оплачено? (y/n): ").lower() == "y"
        order = service.create_order(
            customer, [OrderItem(name, price, quantity)], code, delivery, paid
        )
        print(f"Заказ создан: {order.order_id}, сумма {order.subtotal}, статус {order.status}")
        print("Отчёт:", service.report())
    except (ValueError, OSError) as error:
        print(f"Ошибка: {error}")


if __name__ == "__main__":
    main()
