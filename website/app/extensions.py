"""Расширения Flask, инициализируются в application factory."""
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_wtf import CSRFProtect

db = SQLAlchemy()
login_manager = LoginManager()
csrf = CSRFProtect()

login_manager.login_view = "admin.admin_login"
login_manager.login_message = "Требуется авторизация"
login_manager.login_message_category = "warning"
