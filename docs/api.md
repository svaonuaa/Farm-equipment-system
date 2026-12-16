# Описание REST API

## Базовый URL

`/api/`

## Аутентификация и роли

- **Сотрудник** (`employee`) — просмотр инвентаря, создание заявок, просмотр своих заявок.
- **Заведующий складом** (`storekeeper`) — всё, что может сотрудник + одобрение/отклонение заявок, выдача и приём возврата.

Аутентификация — по токену (DRF TokenAuthentication). Все эндпоинты, кроме `GET /api/equipment/`, требуют аутентификации.

## Эндпоинты

### GET /api/equipment/

Список инвентаря на складе. Доступен без аутентификации (справочник).

**Параметры query:** `category` (id категории, необяз.), `search` (поиск по названию, необяз.).

**Пример ответа:**
```json
[
  {
    "id": 12,
    "name": "Лопата штыковая",
    "category": 3,
    "quantity_total": 20,
    "quantity_available": 15,
    "status": "active"
  }
]
```

### POST /api/requests/

Создание заявки. Доступно роли **employee** и **storekeeper**.

**Тело запроса:**
```json
{
  "comment": "Нужно на уборку картофеля",
  "items": [
    {"equipment": 12, "quantity": 2},
    {"equipment": 15, "quantity": 1}
  ]
}
```

**Пример ответа (201 Created):**
```json
{
  "id": 101,
  "user": 7,
  "status": "new",
  "created_at": "2025-10-01T09:15:00Z",
  "items": [
    {"equipment": 12, "quantity": 2},
    {"equipment": 15, "quantity": 1}
  ]
}
```

### PATCH /api/requests/{id}/approve/

Одобрение заявки. Доступно только роли **storekeeper**.

**Тело запроса:** `{}` (пустое) или `{"comment": "Одобрено"}`.

**Действие:** меняет статус на `approved`, проставляет `approved_at`, уменьшает `quantity_available` у инвентаря.

**Пример ответа:**
```json
{
  "id": 101,
  "status": "approved",
  "approved_at": "2025-10-01T10:00:00Z"
}
```

### PATCH /api/requests/{id}/return/

Возврат инвентаря. Доступно роли **storekeeper** (принимает возврат) и **employee** (сообщает о возврате).

**Тело запроса:** `{}`.

**Действие:** меняет статус на `returned`, проставляет `returned_at`, увеличивает `quantity_available`.

**Пример ответа:**
```json
{
  "id": 101,
  "status": "returned",
  "returned_at": "2025-10-05T17:30:00Z"
}
```

## Сводная таблица

| Метод | URL | Аутентификация | Роли | Назначение |
|---|---|---|---|---|
| GET | /api/equipment/ | нет | все | Список инвентаря |
| POST | /api/requests/ | да | employee, storekeeper | Создать заявку |
| PATCH | /api/requests/{id}/approve/ | да | storekeeper | Одобрить заявку |
| PATCH | /api/requests/{id}/return/ | да | employee, storekeeper | Оформить возврат |