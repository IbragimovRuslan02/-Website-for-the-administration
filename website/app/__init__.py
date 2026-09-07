"""Application factory."""
import os
from datetime import datetime

from flask import Flask

from .config import get_config
from .errors import register_error_handlers
from .extensions import csrf, db, login_manager
from .utils import get_settings, register_jinja_filters


def create_app(config_name: str | None = None) -> Flask:
    """Создаёт и настраивает экземпляр Flask-приложения."""
    app = Flask(
        __name__,
        instance_relative_config=False,
        template_folder="../templates",
        static_folder="../static",
    )
    app.config.from_object(get_config(config_name))

    # Папка для БД и загрузок
    os.makedirs(os.path.dirname(app.config["SQLALCHEMY_DATABASE_URI"].replace("sqlite:///", "")), exist_ok=True)
    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

    # Расширения
    db.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)

    from .models import User

    @login_manager.user_loader
    def load_user(user_id: str):
        return db.session.get(User, int(user_id))

    # Jinja
    register_jinja_filters(app)

    @app.context_processor
    def inject_globals():
        settings = get_settings()
        return dict(
            site_name=settings.get(
                "site_name", "Администрация с.п. Дубовый Умёт"
            ),
            site_phone=settings.get("phone", "+7 (846) 999-00-00"),
            site_email=settings.get("email", "duboviymet@yandex.ru"),
            site_address=settings.get(
                "address",
                "443530, Самарская область, Волжский р-н, "
                "с. Дубовый Умет, ул. Советская, д. 120",
            ),
            footer_text=settings.get(
                "footer_text",
                "© 2025 Администрация сельского поселения Дубовый Умёт",
            ),
            current_year=datetime.now().year,
        )

    # Blueprints
    from .blueprints import admin_bp, public_bp

    app.register_blueprint(public_bp)
    app.register_blueprint(admin_bp)

    # Ошибки
    register_error_handlers(app)

    return app
