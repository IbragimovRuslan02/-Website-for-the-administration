"""Обработчики ошибок."""
from flask import render_template


def register_error_handlers(app):
    @app.errorhandler(404)
    def page_not_found(_e):
        return render_template("404.html"), 404

    @app.errorhandler(500)
    def internal_error(_e):
        return render_template("500.html"), 500
