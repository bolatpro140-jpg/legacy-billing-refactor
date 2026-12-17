# Legacy Billing Service — экзаменационный проект

## Прикладная задача
Учебный сервис оформления заказов: проверяет клиента и товары, рассчитывает скидку и доставку,
назначает статус оплаты, сохраняет заказ в JSON и формирует сводный отчёт. Валюта примера — тенге.

## Структура
- `v1/main.py` — намеренно грязная монолитная версия для демонстрации легаси.
- `src/billing_service/models.py` — модели данных `OrderItem` и `Order`.
- `pricing.py` — расчёт суммы, промокоды и тарифы доставки.
- `service.py` — бизнес-логика создания заказа и отчёта.
- `storage.py` — JSON-репозиторий, изолированный от бизнес-логики.
- `cli.py` — консольный интерфейс.
- `tests/` — автоматические проверки.

## Что было исправлено
| Проблема v1 | Решение v2 |
|---|---|
| God-файл: ввод, расчёт, сохранение, отчёт в одном файле | Разделение на модели, pricing, service, storage, CLI |
| Длинная функция с множеством ветвей | Таблицы `DISCOUNTS` и `DELIVERY_FEES` вместо цепочек if/elif |
| Магические числа и строки | Константы тарифов, скидок и статусов |
| Изменяемый аргумент `items=[]` | Используется обязательный список или безопасное значение по умолчанию |
| Голые `except:` | Обработка конкретных `ValueError` и `OSError` в CLI |
| `input()` / `print()` внутри бизнес-логики | Бизнес-слой возвращает объекты и исключения; ввод/вывод только в CLI |
| Нет типизации и модель данных — словари | Type hints и dataclass |
| Нулевая тестируемость | pytest тестирует расчёты, границы, ошибки, сервис и отчёт |

## Метрики «Было / Стало»
Значения ниже — ориентировочные структурные метрики проекта; перед сдачей замерьте их командами из раздела «Проверки» и обновите таблицу.

| Метрика | Было (v1) | Стало (v2) |
|---|---:|---:|
| Файлы бизнес-логики | 1 монолит | 4 слоя/модуля + CLI |
| Type hints | 0 | Есть во всех основных функциях |
| Модульные тесты | 0 | 11 |
| Цикломатическая сложность | Высокая, ветвления в одной функции | Низкая; тарифы вынесены в словари |
| Ruff warnings | Есть (неиспользуемый импорт, стиль, сложные конструкции) | Цель: 0 |

## Установка и запуск
```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
# source .venv/bin/activate
pip install -e ".[dev]"
python -m billing_service.cli
```

## Проверки качества
```bash
ruff check .
ruff format --check .
pytest -q
radon cc src/billing_service v1 -s
```

## Pre-commit Quality Gate
Linux/macOS:
```bash
chmod +x scripts/pre-commit
cp scripts/pre-commit .git/hooks/pre-commit
```
Windows PowerShell:
```powershell
Copy-Item scripts/pre-commit .git/hooks/pre-commit
```
Git for Windows обычно запускает shell-хуки через установленный Git Bash. Хук блокирует коммит, если Ruff или pytest завершились с ошибкой.

## GitHub Issues / ветки / Pull Requests
Для экзамена нужно показать историю работы в GitHub, а не просто загрузить готовые файлы одним коммитом:
1. Issue: «Разделить монолит и вынести бизнес-логику» → ветка `refactor/service-layer` → PR в `main`.
2. Issue: «Добавить pytest и проверить граничные случаи» → ветка `test/billing-coverage` → PR в `main`.
3. Issue: «Настроить Ruff и pre-commit Quality Gate» → ветка `chore/quality-gate` → PR в `main`.
Создайте Issues и PR вручную на GitHub, прикрепите их к соответствующим веткам и не удаляйте v1.

## Демонстрация
1. Показать `v1/main.py` и объяснить минимум 5 запахов кода.
2. Показать модульную архитектуру v2.
3. Запустить `pytest -q`, `ruff check .` и `ruff format --check .`.
4. Показать отчёт и создание заказа.
5. Временно внести ошибку/грязный формат, выполнить `git commit` и показать, что pre-commit блокирует коммит; затем исправить ошибку и успешно закоммитить.

## Устная защита
Я выбрал сервис оформления заказов, потому что в нём есть понятная бизнес-логика: проверка корзины, скидка, доставка, сохранение и отчёт. В v1 всё находилось в одном файле, поэтому изменения было сложно тестировать. В v2 я разделил код на модели, расчёт, сервис и хранилище. Вынес тарифы и скидки в словари, чтобы новые варианты добавлялись без длинных ветвлений. Бизнес-логика больше не зависит от input() и print(), поэтому её можно тестировать через pytest. Quality Gate автоматически проверяет стиль кода, форматирование и прохождение тестов перед каждым коммитом.

Pre-commit Quality Checks

Before every Git commit, the pre-commit hook automatically runs:

ruff check . — checks code quality.

ruff format --check . — checks formatting.

pytest -q — runs unit tests.

If any check fails, the commit is cancelled.

The hook is located in .git/hooks/pre-commit.

## Pre-commit Quality Checks

Before every Git commit, the pre-commit hook automatically runs:

- `ruff check .` — checks code quality.
- `ruff format --check .` — checks formatting.
- `pytest -q` — runs unit tests.

If any check fails, the commit is cancelled.

The hook is located in `.git/hooks/pre-commit`.