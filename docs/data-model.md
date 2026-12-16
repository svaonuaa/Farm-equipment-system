# ER-диаграмма и модель данных

## ER-диаграмма

```plantuml
@startuml
hide circle
skinparam linetype ortho

entity "User (Django)" as User {
  * id : int <<PK>>
  --
  * username : string
  * email : string
  * role : string
}

entity "Category" as Category {
  * id : int <<PK>>
  --
  * name : string
  description : text
}

entity "Equipment" as Equipment {
  * id : int <<PK>>
  --
  * name : string
  * category_id : int <<FK>>
  * quantity_total : int
  * quantity_available : int
  * status : string
  description : text
}

entity "Request" as Request {
  * id : int <<PK>>
  --
  * user_id : int <<FK>>
  * status : string
  * created_at : datetime
  * approved_at : datetime
  * returned_at : datetime
  comment : text
}

entity "RequestItem" as RequestItem {
  * id : int <<PK>>
  --
  * request_id : int <<FK>>
  * equipment_id : int <<FK>>
  * quantity : int
}

User ||--o{ Request : "создаёт"
Category ||--o{ Equipment : "содержит"
Equipment ||--o{ RequestItem : "входит в"
Request ||--o{ RequestItem : "содержит"
@enduml
```

## Описание сущностей

| Сущность | Назначение | PK | Основные атрибуты | Связи | Ограничения | Django-модель |
|---|---|---|---|---|---|---|
| Category | Категория инвентаря (например, «Ручной инструмент», «Техника») | id | name (str, обяз.), description (text, необяз.) | 1:N с Equipment | name уникально | `Category` |
| Equipment | Единица инвентаря на складе | id | name (str, обяз.), category (FK), quantity_total (int, обяз.), quantity_available (int, обяз.), status (str), description (text) | N:1 к Category; 1:N к RequestItem | quantity_available ≤ quantity_total; quantity_available ≥ 0 | `Equipment` |
| Request | Заявка сотрудника на выдачу инвентаря | id | user (FK), status (str), created_at, approved_at, returned_at, comment (text) | N:1 к User; 1:N к RequestItem | status ∈ {new, approved, rejected, returned} | `Request` |
| RequestItem | Позиция заявки — связка M:N между Request и Equipment | id | request (FK), equipment (FK), quantity (int, обяз.) | N:1 к Request; N:1 к Equipment | quantity > 0; уникальность (request, equipment) | `RequestItem` |

## Словарь данных

| Сущность | Атрибут | Тип | Обязательность | Пример | Назначение |
|---|---|---|---|---|---|
| Equipment | id | int | обяз. | 12 | Первичный ключ |
| Equipment | name | varchar(150) | обяз. | «Лопата штыковая» | Название инвентаря |
| Equipment | category_id | int (FK) | обяз. | 3 | Ссылка на категорию |
| Equipment | quantity_total | int | обяз. | 20 | Всего единиц на складе |
| Equipment | quantity_available | int | обяз. | 15 | Доступно к выдаче |
| Equipment | status | varchar(20) | обяз. | «active» | Статус (active/repair/write-off) |
| Request | id | int | обяз. | 101 | Первичный ключ |
| Request | user_id | int (FK) | обяз. | 7 | Кто создал заявку |
| Request | status | varchar(20) | обяз. | «approved» | Статус заявки |
| Request | created_at | datetime | обяз. | 2025-10-01 09:15 | Дата создания |
| Request | approved_at | datetime | необяз. | 2025-10-01 10:00 | Дата одобрения |
| Request | returned_at | datetime | необяз. | 2025-10-05 17:30 | Дата возврата |
| RequestItem | request_id | int (FK) | обяз. | 101 | Заявка |
| RequestItem | equipment_id | int (FK) | обяз. | 12 | Позиция инвентаря |
| RequestItem | quantity | int | обяз. | 2 | Сколько запрошено |

## Пояснения

Выделение `Category` и `Equipment` обусловлено тем, что инвентарь удобно
группировать по категориям и хранить справочник отдельно от заявок.
Сущность `Request` фиксирует факт обращения сотрудника и его статус, а
`RequestItem` реализует связь M:N (одна заявка — много позиций, один
инвентарь — во многих заявках). Ключевые ограничения целостности:
`quantity_available ≤ quantity_total`, неотрицательность количества,
уникальность пары (request, equipment). Модель поддерживает BPMN-процесс:
создание `Request` соответствует «Создать заявку», одобрение — смена
статуса на `approved` с проставлением `approved_at`, выдача уменьшает
`quantity_available`, возврат увеличивает его обратно и ставит
`returned_at`.