# Legacy Billing Service v1 — намеренно монолитная версия для рефакторинга.
# Здесь смешаны ввод, бизнес-логика, сохранение и форматирование результата.
import json
import os
import sys
import requests  # неиспользуемый импорт — одна из проблем легаси
from datetime import datetime

DATA_FILE = "orders.json"

def process_order(customer, items=[], discount_code="", delivery_type="standard", paid=False):
    # Магические значения, дублирование проверок и сложная логика
    if customer == "":
        print("Ошибка: клиент не указан")
        return None
    if len(items) == 0:
        print("Ошибка: корзина пуста")
        return None
    total = 0
    for item in items:
        if "name" not in item or "price" not in item or "qty" not in item:
            print("Ошибка: неправильный товар")
            return None
        if item["price"] < 0 or item["qty"] < 1:
            print("Ошибка: цена или количество некорректны")
            return None
        total += item["price"] * item["qty"]
    if discount_code == "STUDENT":
        total = total - total * 0.10
    elif discount_code == "VIP":
        total = total - total * 0.20
    elif discount_code == "WELCOME":
        total = total - total * 0.05
    elif discount_code == "NONE":
        total = total
    else:
        print("Ошибка: неизвестный промокод")
        return None
    if delivery_type == "standard":
        total += 500
    elif delivery_type == "express":
        total += 1500
    elif delivery_type == "pickup":
        total += 0
    elif delivery_type == "courier":
        total += 1000
    else:
        print("Ошибка: неизвестная доставка")
        return None
    if paid == True:
        status = "paid"
    else:
        status = "pending"
    order = {
        "id": datetime.now().strftime("%Y%m%d%H%M%S"),
        "customer": customer,
        "items": items,
        "subtotal": round(total, 2),
        "status": status,
        "created_at": datetime.now().isoformat()
    }
    try:
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
        else:
            data = []
        data.append(order)
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    except:
        print("Не удалось сохранить заказ")
        return None
    print("Заказ оформлен")
    print("Клиент:", customer)
    print("Сумма:", total)
    print("Статус:", status)
    return order

def report_orders():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
        except:
            data = []
    else:
        data = []
    paid = []
    pending = []
    total_paid = 0
    total_pending = 0
    for order in data:
        if order["status"] == "paid":
            paid.append(order)
            total_paid += order["subtotal"]
        elif order["status"] == "pending":
            pending.append(order)
            total_pending += order["subtotal"]
    print("Всего заказов:", len(data))
    print("Оплачено:", len(paid), "сумма", total_paid)
    print("Ожидают оплату:", len(pending), "сумма", total_pending)
    return {"all": data, "paid": paid, "pending": pending,
            "paid_total": total_paid, "pending_total": total_pending}

def main():
    print("LEGACY BILLING")
    customer = input("Имя клиента: ")
    item_name = input("Товар: ")
    try:
        price = float(input("Цена: "))
        qty = int(input("Количество: "))
    except:
        print("Введите число")
        return
    code = input("Промокод (STUDENT/VIP/WELCOME/NONE): ")
    delivery = input("Доставка (standard/express/pickup/courier): ")
    paid = input("Оплачено? (y/n): ").lower() == "y"
    process_order(customer, [{"name": item_name, "price": price, "qty": qty}],
                  code, delivery, paid)
    report_orders()

if __name__ == "__main__":
    main()
