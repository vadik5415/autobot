"""Точка входа Telegram-бота."""

from __future__ import annotations

import logging

from telegram.ext import Application, CommandHandler, MessageHandler, filters

from config import get_settings
from database.models import Base
from database.database import engine
from handlers.admin import status_command
from handlers.conversation import build_conversation_handler, cancel_command
from handlers.start import help_command, start_command
from messages import UNKNOWN_TEXT
from utils.logger import setup_logging


async def unknown_handler(update, context) -> None:
    """Обработчик неизвестных команд и сообщений вне контекста."""

    if update.message:
        await update.message.reply_text(UNKNOWN_TEXT)


def main() -> None:
    """Запуск приложения."""

    settings = get_settings()
    setup_logging(settings.log_level)
    logger = logging.getLogger(__name__)

    Base.metadata.create_all(bind=engine)

    application = Application.builder().token(settings.bot_token).build()

    application.add_handler(CommandHandler("start", start_command))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("status", status_command))
    application.add_handler(CommandHandler("cancel", cancel_command))
    application.add_handler(build_conversation_handler())
    application.add_handler(MessageHandler(filters.COMMAND, unknown_handler))

    logger.info("Бот запущен")
    application.run_polling()


if __name__ == "__main__":
    main()
