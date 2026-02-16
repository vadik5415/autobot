"""Скрипт ручной инициализации БД."""

from database.database import engine
from database.models import Base


if __name__ == "__main__":
    Base.metadata.create_all(bind=engine)
    print("База данных инициализирована")
