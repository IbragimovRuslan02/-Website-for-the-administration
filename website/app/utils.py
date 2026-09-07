"""Вспомогательные функции."""
import os
import re
import secrets
from datetime import datetime
from functools import wraps

from flask import current_app, redirect, url_for, flash
from flask_login import current_user, login_required

from .extensions import db
from .models import Settings


# ─────────────── Декораторы и хелперы ───────────────

def admin_required(view):
    """Декоратор: требует роль admin."""

    @wraps(view)
    @login_required
    def decorated(*args, **kwargs):
        if not current_user.is_admin:
            flash("Недостаточно прав доступа", "danger")
            return redirect(url_for("admin.admin_dashboard"))
        return view(*args, **kwargs)

    return decorated


def get_settings() -> dict:
    """Возвращает все настройки как словарь."""
    return {s.key: s.value for s in Settings.query.all()}


# ─────────────── Работа с файлами ───────────────

def allowed_file(filename: str, allowed_ext: set[str]) -> bool:
    """Проверяет расширение файла по белому списку."""
    return "." in filename and filename.rsplit(".", 1)[1].lower() in allowed_ext


def save_file(file_obj, subfolder: str = "") -> str | None:
    """Сохраняет файл с уникальным именем и возвращает относительный путь."""
    if not file_obj or not file_obj.filename:
        return None

    ext = file_obj.filename.rsplit(".", 1)[1].lower()
    unique_name = (
        f"{datetime.now().strftime('%Y%m%d_%H%M%S')}_{secrets.token_hex(4)}.{ext}"
    )
    upload_dir = os.path.join(current_app.config["UPLOAD_FOLDER"], subfolder)
    os.makedirs(upload_dir, exist_ok=True)

    filepath = os.path.join(upload_dir, unique_name)
    file_obj.save(filepath)

    return os.path.join(subfolder, unique_name) if subfolder else unique_name


def delete_file(relative_path: str) -> None:
    """Удаляет файл из UPLOAD_FOLDER, если он существует."""
    if not relative_path:
        return
    full_path = os.path.join(current_app.config["UPLOAD_FOLDER"], relative_path)
    if os.path.exists(full_path):
        os.remove(full_path)


def format_filesize(size_bytes: int) -> str:
    """Человекочитаемый формат размера файла."""
    if size_bytes < 1024:
        return f"{size_bytes} Б"
    if size_bytes < 1024 * 1024:
        return f"{size_bytes / 1024:.1f} КБ"
    return f"{size_bytes / (1024 * 1024):.1f} МБ"


# ─────────────── Jinja-фильтры ───────────────

def highlight_filter(text, query: str) -> str:
    """Подсвечивает вхождения query в text тегом <mark>."""
    if not query:
        return text
    pattern = re.compile(f"({re.escape(query)})", re.IGNORECASE)
    return pattern.sub(r"<mark>\1</mark>", str(text))


def register_jinja_filters(app) -> None:
    app.add_template_filter(highlight_filter, "highlight")
