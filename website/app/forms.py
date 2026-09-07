"""WTForms-формы приложения."""
from flask_wtf import FlaskForm
from wtforms import (
    BooleanField,
    FileField,
    IntegerField,
    PasswordField,
    SelectField,
    StringField,
    TextAreaField,
)
from wtforms.validators import DataRequired, Email, Length, Optional


class FeedbackForm(FlaskForm):
    """Форма обращения гражданина."""

    full_name = StringField(
        "ФИО", validators=[DataRequired(), Length(min=5, max=150)]
    )
    email = StringField("Email", validators=[DataRequired(), Email()])
    phone = StringField("Телефон", validators=[Optional(), Length(max=20)])
    subject = StringField(
        "Тема обращения", validators=[DataRequired(), Length(min=3, max=255)]
    )
    message = TextAreaField(
        "Текст обращения", validators=[DataRequired(), Length(min=20)]
    )
    consent = BooleanField(
        "Согласие на обработку персональных данных",
        validators=[DataRequired(message="Необходимо согласие")],
    )


class LoginForm(FlaskForm):
    """Форма входа в админ-панель."""

    username = StringField("Логин", validators=[DataRequired()])
    password = PasswordField("Пароль", validators=[DataRequired()])


class NewsForm(FlaskForm):
    """Форма создания/редактирования новости."""

    title = StringField("Заголовок", validators=[DataRequired(), Length(max=255)])
    content = TextAreaField("Текст новости", validators=[DataRequired()])
    short_desc = TextAreaField(
        "Краткое описание", validators=[Optional(), Length(max=500)]
    )
    image = FileField("Изображение")
    is_active = BooleanField("Опубликовать")


class DocumentForm(FlaskForm):
    """Форма загрузки документа."""

    title = StringField(
        "Название документа", validators=[DataRequired(), Length(max=255)]
    )
    category_id = SelectField("Категория", coerce=int, validators=[DataRequired()])
    file = FileField("Файл документа", validators=[DataRequired()])
    is_active = BooleanField("Опубликовать")


class PageForm(FlaskForm):
    """Форма статической страницы."""

    title = StringField("Заголовок", validators=[DataRequired(), Length(max=255)])
    content = TextAreaField("Содержимое", validators=[DataRequired()])


class SettingsForm(FlaskForm):
    """Форма общих настроек сайта."""

    site_name = StringField("Название сайта")
    phone = StringField("Телефон")
    email = StringField("Email")
    address = StringField("Адрес")
    footer_text = TextAreaField("Текст в подвале")


class EmployeeForm(FlaskForm):
    """Форма сотрудника администрации."""

    full_name = StringField("ФИО", validators=[DataRequired(), Length(max=150)])
    position = StringField("Должность", validators=[DataRequired(), Length(max=200)])
    phone = StringField("Телефон")
    reception_hours = StringField("Часы приёма")
    photo = FileField("Фотография")
    sort_order = IntegerField("Порядок сортировки", default=0)
    is_active = BooleanField("Активен")


class CategoryForm(FlaskForm):
    """Форма категории документов."""

    name = StringField(
        "Название категории", validators=[DataRequired(), Length(max=100)]
    )
    parent_id = SelectField(
        "Родительская категория", coerce=int, validators=[Optional()]
    )
    sort_order = IntegerField("Порядок сортировки", default=0)


class AnswerForm(FlaskForm):
    """Форма ответа на обращение гражданина."""

    answer = TextAreaField("Ответ", validators=[DataRequired(), Length(min=5)])
    status = SelectField(
        "Статус",
        choices=[("new", "Новое"), ("in_progress", "В работе"), ("done", "Выполнено")],
    )
