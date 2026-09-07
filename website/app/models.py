"""Модели базы данных."""
from datetime import datetime

from flask_login import UserMixin
from werkzeug.security import check_password_hash, generate_password_hash

from .extensions import db


class User(UserMixin, db.Model):
    """Пользователи системы (администраторы / редакторы)."""

    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    full_name = db.Column(db.String(100), nullable=False)
    role = db.Column(db.String(20), default="editor")  # admin / editor
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Связи
    news_list = db.relationship("News", backref="author", lazy="dynamic")
    documents_list = db.relationship("Document", backref="author", lazy="dynamic")

    def set_password(self, raw_password: str) -> None:
        self.password = generate_password_hash(raw_password, method="pbkdf2:sha256")

    def check_password(self, raw_password: str) -> bool:
        return check_password_hash(self.password, raw_password)

    @property
    def is_admin(self) -> bool:
        return self.role == "admin"

    def __repr__(self) -> str:
        return f"<User {self.username} ({self.role})>"


class News(db.Model):
    """Новости поселения."""

    __tablename__ = "news"

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    title = db.Column(db.String(255), nullable=False)
    content = db.Column(db.Text, nullable=False)
    short_desc = db.Column(db.String(500), default="")
    image = db.Column(db.String(255), default=None)
    author_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    is_active = db.Column(db.Boolean, default=True)

    def __repr__(self) -> str:
        return f"<News #{self.id} {self.title!r}>"


class Category(db.Model):
    """Категории документов (с поддержкой вложенности)."""

    __tablename__ = "categories"

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(100), nullable=False)
    parent_id = db.Column(db.Integer, db.ForeignKey("categories.id"), nullable=True)
    sort_order = db.Column(db.Integer, default=0)

    parent = db.relationship(
        "Category", remote_side=[id], backref=db.backref("children", lazy="dynamic")
    )
    documents = db.relationship("Document", backref="category", lazy="dynamic")

    def __repr__(self) -> str:
        return f"<Category {self.name!r}>"


class Document(db.Model):
    """Документы (НПА, постановления и т.д.)."""

    __tablename__ = "documents"

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    title = db.Column(db.String(255), nullable=False)
    file_path = db.Column(db.String(255), nullable=False)
    file_size = db.Column(db.Integer, default=0)
    category_id = db.Column(
        db.Integer, db.ForeignKey("categories.id"), nullable=False
    )
    author_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    is_active = db.Column(db.Boolean, default=True)

    def __repr__(self) -> str:
        return f"<Document #{self.id} {self.title!r}>"


class Feedback(db.Model):
    """Обращения граждан."""

    __tablename__ = "feedback"

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    full_name = db.Column(db.String(150), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(20), default="")
    subject = db.Column(db.String(255), nullable=False)
    message = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(20), default="new")  # new / in_progress / done
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    answer = db.Column(db.Text, default="")
    answered_at = db.Column(db.DateTime, nullable=True)

    def __repr__(self) -> str:
        return f"<Feedback #{self.id} {self.subject!r}>"


class Page(db.Model):
    """Статические страницы (О поселении, Контакты и т.д.)."""

    __tablename__ = "pages"

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    slug = db.Column(db.String(100), unique=True, nullable=False)
    title = db.Column(db.String(255), nullable=False)
    content = db.Column(db.Text, nullable=False)
    updated_at = db.Column(
        db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )

    def __repr__(self) -> str:
        return f"<Page {self.slug!r}>"


class Settings(db.Model):
    """Произвольные настройки сайта (ключ-значение)."""

    __tablename__ = "settings"

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    key = db.Column(db.String(50), unique=True, nullable=False)
    value = db.Column(db.Text, default="")

    def __repr__(self) -> str:
        return f"<Settings {self.key}={self.value!r}>"


class Employee(db.Model):
    """Сотрудники администрации (для страницы «Администрация»)."""

    __tablename__ = "employees"

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    full_name = db.Column(db.String(150), nullable=False)
    position = db.Column(db.String(200), nullable=False)
    phone = db.Column(db.String(30), default="")
    reception_hours = db.Column(db.String(200), default="")
    photo = db.Column(db.String(255), default=None)
    sort_order = db.Column(db.Integer, default=0)
    is_active = db.Column(db.Boolean, default=True)

    def __repr__(self) -> str:
        return f"<Employee {self.full_name!r}>"
