"""Конфигурация приложения и загрузка переменных окружения."""

from __future__ import annotations

import os
from dataclasses import dataclass
from typing import List

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    """Настройки бота и инфраструктуры."""

    bot_token: str
    manager_chat_id: int
    admin_ids: List[int]
    database_url: str
    log_level: str



def _parse_int_list(raw_value: str) -> List[int]:
    """Преобразует CSV-строку в список int, игнорируя пустые элементы."""

    result: List[int] = []
    for item in (raw_value or "").split(","):
        item = item.strip()
        if not item:
            continue
        result.append(int(item))
    return result



def get_settings() -> Settings:
    """Возвращает валидированные настройки из .env."""

    token = os.getenv("BOT_TOKEN", "").strip()
    if not token:
        raise ValueError("Переменная BOT_TOKEN обязательна.")

    manager_chat_id_raw = os.getenv("MANAGER_CHAT_ID", "").strip()
    if not manager_chat_id_raw:
        raise ValueError("Переменная MANAGER_CHAT_ID обязательна.")

    return Settings(
        bot_token=token,
        manager_chat_id=int(manager_chat_id_raw),
        admin_ids=_parse_int_list(os.getenv("ADMIN_IDS", "")),
        database_url=os.getenv("DATABASE_URL", "sqlite:///car_import_bot.db"),
        log_level=os.getenv("LOG_LEVEL", "INFO"),
    )
