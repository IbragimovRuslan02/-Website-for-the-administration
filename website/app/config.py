"""Конфигурация приложения."""
import os
import secrets
from datetime import timedelta
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent


class BaseConfig:
    """Базовые настройки."""

    SECRET_KEY = os.environ.get("SECRET_KEY") or secrets.token_hex(32)

    # База данных
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL",
        f"sqlite:///{BASE_DIR / 'instance' / 'duboviymet.db'}",
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Загрузки
    UPLOAD_FOLDER = os.environ.get(
        "UPLOAD_FOLDER", str(BASE_DIR / "uploads")
    )
    MAX_CONTENT_LENGTH = 20 * 1024 * 1024  # 20 МБ

    # Сессия
    PERMANENT_SESSION_LIFETIME = timedelta(minutes=30)

    # CSRF
    WTF_CSRF_TIME_LIMIT = None  # без ограничения по времени для удобства

    # Разрешённые расширения
    ALLOWED_IMAGE_EXT = {"png", "jpg", "jpeg", "gif", "webp"}
    ALLOWED_DOC_EXT = {"pdf", "doc", "docx", "xls", "xlsx", "rtf", "odt", "txt"}


class DevelopmentConfig(BaseConfig):
    DEBUG = True


class ProductionConfig(BaseConfig):
    DEBUG = False


config_by_name = {
    "development": DevelopmentConfig,
    "production": ProductionConfig,
}


def get_config(name: str | None = None):
    """Возвращает класс конфигурации по имени окружения."""
    env = name or os.environ.get("FLASK_ENV", "development")
    return config_by_name.get(env, DevelopmentConfig)
