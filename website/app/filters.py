"""Фильтры Jinja2 — вынесены для удобства."""
from .utils import highlight_filter, register_jinja_filters  # noqa: F401

__all__ = ["highlight_filter", "register_jinja_filters"]
