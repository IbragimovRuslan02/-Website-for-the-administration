"""Регистрация blueprints."""
from .public import bp as public_bp
from .admin import bp as admin_bp

__all__ = ["public_bp", "admin_bp"]
