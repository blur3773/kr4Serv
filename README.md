# Контрольная работа №4 (FastAPI)

Проект выполнен по дисциплине «Технологии разработки серверных приложений» и закрывает задания 9.1, 10.1, 10.2, 11.1 и 11.2.

## Что реализовано

1. Миграции базы данных через Alembic:
- начальная миграция создаёт таблицу `products` с полями `id`, `title`, `price`, `count`;
- вторая миграция добавляет поле `description` с ограничением `NOT NULL`.

2. Пользовательская обработка ошибок в FastAPI:
- два кастомных исключения с разными статус-кодами;
- единый формат ответа об ошибке через Pydantic-модели;
- обработчик ошибок валидации входных данных.

3. API для пользователей с in-memory хранилищем:
- `POST /users`;
- `GET /users/{user_id}`;
- `DELETE /users/{user_id}`.

4. Тестирование:
- синхронные тесты для кастомных ошибок и валидации;
- асинхронные тесты через `pytest-asyncio` + `httpx.AsyncClient` + `ASGITransport`;
- генерация тестовых данных через `Faker`;
- изоляция состояния между тестами.

## Стек

- Python 3.9+
- FastAPI
- SQLAlchemy
- Alembic
- Pytest
- pytest-asyncio
- HTTPX
- Faker

## Установка и запуск

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Запуск приложения:

```bash
python3 -m uvicorn app.main:app --reload
```

Документация API:
- `http://127.0.0.1:8000/docs`
- `http://127.0.0.1:8000/redoc`

## Проверка миграций (задание 9.1)

```bash
rm -f app.db
python3 -m alembic upgrade 20260505_01
python3 scripts/seed_products_before_second_migration.py
python3 scripts/show_products.py
python3 -m alembic upgrade head
python3 scripts/show_products.py
```

Проверка через API:

```bash
curl http://127.0.0.1:8000/products/1
```

## Проверка кастомных ошибок и валидации (10.1, 10.2)

```bash
curl "http://127.0.0.1:8000/demo/exception-a"
curl "http://127.0.0.1:8000/demo/exception-b/999"
```

```bash
curl -X POST "http://127.0.0.1:8000/demo/validate-user" \
  -H "Content-Type: application/json" \
  -d '{"username":"user","age":17,"email":"bad","password":"123"}'
```

## Запуск тестов (11.1, 11.2)

```bash
python3 -m pytest -q
```

Ожидаемый результат: все тесты в статусе `passed`.

## Структура проекта

```text
app/
  config.py
  database.py
  exceptions.py
  main.py
  models.py
  schemas.py
alembic/
  env.py
  versions/
    20260505_01_create_products.py
    20260505_02_add_description_to_products.py
scripts/
  seed_products_before_second_migration.py
  show_products.py
tests/
  conftest.py
  test_custom_errors_and_validation.py
  test_users_sync.py
  test_users_async.py
```
