# sb1-classifieds-site — Доска объявлений

Backend сайта объявлений на Django + DRF. Регистрация и авторизация по JWT, восстановление пароля через email, CRUD объявлений и отзывов, поиск объявлений по названию. Роли: пользователь и администратор (админ управляет любыми объявлениями, пользователь — только своими).

## Стек

- Python 3.14, Django 6, Django REST Framework
- PostgreSQL 17
- JWT (SimpleJWT), Djoser (регистрация, сброс пароля)
- django-filter (поиск/фильтрация), drf-yasg (Swagger, Redoc)
- Docker, docker compose, Poetry

## Запуск через Docker

1. Скопируйте шаблон переменных окружения и заполните его:

```bash
cp env.template .env
```

2. Соберите и запустите контейнеры (миграции применяются автоматически):

```bash
docker compose up -d --build
```

3. Проект доступен по адресу: http://localhost:8000
   Документация API: http://localhost:8000/api/swagger/ (или /api/redoc/)

4. Для создания администратора:

```bash
docker compose exec backend python manage.py createsuperuser
```

## Локальный запуск (без Docker)

```bash
poetry install
python manage.py migrate
python manage.py runserver
```

## Переменные окружения (.env)

| Переменная | Описание | Пример |
|---|---|---|
| `SECRET_KEY` | Секретный ключ Django | — |
| `DB_HOST` | Хост БД | `db` (Docker) / `localhost` |
| `DB_PORT` | Порт БД | `5432` |
| `POSTGRES_NAME` | Имя базы данных | `ads_db` |
| `POSTGRES_USER` | Пользователь БД | `postgres` |
| `POSTGRES_PASSWORD` | Пароль БД | — |
| `EMAIL_HOST` | SMTP-сервер | `smtp.yandex.ru` |
| `EMAIL_PORT` | Порт SMTP | `465` |
| `EMAIL_USE_TLS` | STARTTLS (`true`/`false`) | `false` |
| `EMAIL_USE_SSL` | SSL (`true`/`false`) | `true` |
| `EMAIL_HOST_USER` | Адрес отправителя | `user@yandex.ru` |
| `EMAIL_HOST_PASSWORD` | Пароль приложения почты (не пароль от аккаунта) | — |
| `SSL_CERT_FILE` | Путь к SSL-сертификатам (только для MacOS) | — |

По умолчанию письма выводятся в консоль (console backend). Для реальной отправки раскомментируйте SMTP-настройки в `config/settings.py` (блок `MAILERS`). `EMAIL_USE_TLS` и `EMAIL_USE_SSL` не включаются одновременно: для Яндекса порт 465 — SSL, порт 587 — TLS.

## API

Документация: Swagger — `/api/swagger/`, Redoc — `/api/redoc/`.

| Метод | URL | Доступ | Описание |
|---|---|---|---|
| POST | `/users/register/` | Все | Регистрация |
| POST | `/users/reset_password/` | Все | Запрос сброса пароля (письмо на email) |
| POST | `/users/reset_password_confirm/` | Все | Подтверждение сброса пароля |
| GET/PATCH/DELETE | `/users/profile/` | Авторизован | Профиль текущего пользователя |
| POST | `/api/token/` | Все | Получение JWT-токена (access/refresh) |
| POST | `/api/token/refresh/` | Все | Обновление access-токена |
| GET | `/api/ads/` | Все | Список объявлений (поиск: `?search=`) |
| POST | `/api/ads/` | Авторизован | Создание объявления |
| GET | `/api/ads/{id}/` | Авторизован | Просмотр объявления |
| PATCH/DELETE | `/api/ads/{id}/` | Владелец или админ | Изменение/удаление объявления |
| GET | `/api/ads/{ad_id}/reviews/` | Авторизован | Отзывы объявления (новые сверху) |
| POST | `/api/ads/{ad_id}/reviews/` | Авторизован | Создание отзыва |
| PATCH/DELETE | `/api/ads/{ad_id}/reviews/{id}/` | Автор отзыва или админ | Изменение/удаление отзыва |

Защищённые эндпоинты требуют заголовок `Authorization: Bearer <access-токен>`. Срок жизни access-токена — 15 минут, refresh — 1 сутки.

## Тесты
Проект покрыт интеграционными тестами (Pytest + pytest-django) — 18 тестов на права доступа, CRUD объявлений и отзывы. 
Покрытие кода — 99%.
Непокрытые строки: строковое представление модели (__str__). 
Это вспомогательный код, не содержащий бизнес-логики.
```bash
pytest --cov=ads --cov-report=term-missing   # тесты с отчётом покрытия
```

## Автор

Pavel Shalev
