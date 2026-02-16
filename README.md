# Car Import Telegram Bot

Telegram-бот для автоматизации приема и квалификации заявок на привоз автомобилей из-за рубежа.

## Возможности

- Многошаговый диалог (ConversationHandler) с валидацией данных.
- Хранение пользователей и заявок в SQLite через SQLAlchemy.
- Автоматический перевод на менеджера в сложных кейсах.
- Уведомления менеджеру в Telegram-чат с приоритетом заявки.
- Команды `/start`, `/help`, `/cancel`, `/restart`, `/new_order`, `/status`.
- Логирование действий в `bot.log`.

## Структура

```text
car_import_bot/
├── .env
├── .env.example
├── requirements.txt
├── README.md
├── main.py
├── config.py
├── messages.py
├── database/
│   ├── __init__.py
│   ├── models.py
│   └── database.py
├── handlers/
│   ├── __init__.py
│   ├── start.py
│   ├── conversation.py
│   ├── admin.py
│   └── utils.py
├── keyboards/
│   ├── __init__.py
│   └── reply_keyboards.py
└── utils/
    ├── __init__.py
    ├── validators.py
    └── logger.py
```

## Установка

1. Убедитесь, что установлен Python 3.10+.
2. Перейдите в директорию проекта:
   ```bash
   cd car_import_bot
   ```
3. Создайте виртуальное окружение и активируйте его:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```
4. Установите зависимости:
   ```bash
   pip install -r requirements.txt
   ```
5. Создайте `.env` на основе шаблона:
   ```bash
   cp .env.example .env
   ```
6. Заполните переменные окружения.

## Переменные окружения

- `BOT_TOKEN` — токен бота.
- `MANAGER_CHAT_ID` — ID чата/канала менеджеров.
- `ADMIN_IDS` — список ID администраторов через запятую.
- `DATABASE_URL` — URL базы (по умолчанию SQLite).
- `LOG_LEVEL` — уровень логирования.

## Запуск

```bash
python main.py
```

При первом запуске таблицы в БД создаются автоматически.


## Как проверить работу

### Локально (рекомендуется сначала)

1. Заполните `.env` реальными значениями (`BOT_TOKEN`, `MANAGER_CHAT_ID`).
2. Запустите:
   ```bash
   python main.py
   ```
3. В Telegram:
   - отправьте `/start`,
   - пройдите весь сценарий,
   - проверьте, что заявка пришла в менеджерский чат,
   - проверьте `/status` и `/cancel`.

### На VPS

После локальной проверки перенесите проект на VPS и запустите одним из вариантов:

- напрямую через `python main.py` под `systemd`,
- или через Docker / Docker Compose (см. ниже).

Практика: сначала проверка локально, затем deployment на VPS.

## Docker-развертывание

Да, Docker-конфигурация добавлена:

- `Dockerfile`
- `docker-compose.yml`

### Запуск через Docker Compose

```bash
docker compose up -d --build
```

### Просмотр логов

```bash
docker compose logs -f bot
```

### Остановка

```bash
docker compose down
```

## Переключение на PostgreSQL

Измените `DATABASE_URL` в `.env`, например:

```dotenv
DATABASE_URL=postgresql+psycopg2://user:password@localhost:5432/car_import
```

И установите драйвер:

```bash
pip install psycopg2-binary
```

## Edge cases, которые обработаны

- Повторный `/start` — пользователь обновляется/создаётся идемпотентно.
- Неверный телефон/email — мягкая валидация с повторным вводом.
- "Не определился" по марке или слишком низкий бюджет — эскалация менеджеру.
- Сообщение вне контекста с запросом менеджера — перевод в сценарий консультации.
- `/cancel` очищает состояние и завершает диалог.

## Примечание по production

Для продакшна рекомендуется:

- запустить бот под `systemd`/`supervisor`,
- включить внешнее хранение логов,
- добавить миграции (Alembic),
- хранить секреты в защищенном Vault/Secrets Manager.
