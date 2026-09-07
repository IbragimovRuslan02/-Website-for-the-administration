"""Маршруты административной панели."""
import os
import re
from datetime import datetime

from flask import (
    Blueprint, current_app, flash, jsonify, redirect, render_template,
    request, send_from_directory, url_for,
)
from flask_login import current_user, login_required, login_user, logout_user

from ..extensions import db
from ..forms import (
    AnswerForm, CategoryForm, DocumentForm, EmployeeForm, LoginForm,
    NewsForm, PageForm, SettingsForm,
)
from ..models import (
    Category, Document, Employee, Feedback, News, Page, Settings, User,
)
from ..utils import (
    admin_required, allowed_file, delete_file, get_settings, save_file,
)

bp = Blueprint("admin", __name__, url_prefix="/admin")


# ─────────────────────── Auth ───────────────────────

@bp.route("/login", methods=["GET", "POST"])
def admin_login():
    if current_user.is_authenticated:
        return redirect(url_for("admin.admin_dashboard"))

    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data.strip()).first()
        if user and user.check_password(form.password.data):
            login_user(user, remember=False)
            from flask import session
            session.permanent = True
            flash(f"Добро пожаловать, {user.full_name}!", "success")
            return redirect(url_for("admin.admin_dashboard"))
        flash("Неверный логин или пароль", "danger")

    return render_template("admin/login.html", form=form)


@bp.route("/logout")
@login_required
def admin_logout():
    logout_user()
    flash("Вы вышли из системы", "info")
    return redirect(url_for("admin.admin_login"))


# ─────────────────────── Dashboard ───────────────────────

@bp.route("/")
@bp.route("")
@login_required
def admin_dashboard():
    stats = {
        "news_count": News.query.filter_by(is_active=True).count(),
        "documents_count": Document.query.filter_by(is_active=True).count(),
        "feedback_new": Feedback.query.filter_by(status="new").count(),
        "feedback_total": Feedback.query.count(),
        "pages_count": Page.query.count(),
        "employees_count": Employee.query.filter_by(is_active=True).count(),
    }
    recent_feedback = (
        Feedback.query.filter_by(status="new")
        .order_by(Feedback.created_at.desc())
        .limit(5)
        .all()
    )
    recent_news = News.query.order_by(News.created_at.desc()).limit(5).all()
    return render_template(
        "admin/dashboard.html",
        stats=stats,
        recent_feedback=recent_feedback,
        recent_news=recent_news,
    )


# ─────────────────────── News ───────────────────────

@bp.route("/news")
@login_required
def admin_news():
    news_list = News.query.order_by(News.created_at.desc()).all()
    return render_template("admin/news.html", news_list=news_list)


@bp.route("/news/add", methods=["GET", "POST"])
@login_required
def admin_news_add():
    form = NewsForm()
    if form.validate_on_submit():
        image_path = None
        if form.image.data and allowed_file(
            form.image.data.filename, current_app.config["ALLOWED_IMAGE_EXT"]
        ):
            image_path = save_file(form.image.data, "images")

        news_item = News(
            title=form.title.data.strip(),
            content=form.content.data,
            short_desc=form.short_desc.data.strip() if form.short_desc.data else "",
            image=image_path,
            author_id=current_user.id,
            is_active=form.is_active.data,
        )
        db.session.add(news_item)
        db.session.commit()
        flash("Новость успешно добавлена", "success")
        return redirect(url_for("admin.admin_news"))

    return render_template("admin/news_form.html", form=form, title="Добавление новости")


@bp.route("/news/edit/<int:news_id>", methods=["GET", "POST"])
@login_required
def admin_news_edit(news_id):
    news_item = News.query.get_or_404(news_id)
    form = NewsForm(obj=news_item)

    if request.method == "GET":
        form.is_active.data = news_item.is_active

    if form.validate_on_submit():
        if form.image.data and allowed_file(
            form.image.data.filename, current_app.config["ALLOWED_IMAGE_EXT"]
        ):
            new_path = save_file(form.image.data, "images")
            if news_item.image:
                delete_file(news_item.image)
            news_item.image = new_path

        news_item.title = form.title.data.strip()
        news_item.content = form.content.data
        news_item.short_desc = form.short_desc.data.strip() if form.short_desc.data else ""
        news_item.is_active = form.is_active.data
        db.session.commit()
        flash("Новость успешно обновлена", "success")
        return redirect(url_for("admin.admin_news"))

    return render_template(
        "admin/news_form.html",
        form=form,
        title="Редактирование новости",
        news=news_item,
    )


@bp.route("/news/delete/<int:news_id>", methods=["POST"])
@login_required
def admin_news_delete(news_id):
    news_item = News.query.get_or_404(news_id)
    news_item.is_active = False
    db.session.commit()
    flash("Новость скрыта", "info")
    return redirect(url_for("admin.admin_news"))


# ─────────────────────── Documents ───────────────────────

@bp.route("/documents")
@login_required
def admin_documents():
    docs = Document.query.order_by(Document.created_at.desc()).all()
    return render_template("admin/documents.html", documents=docs)


@bp.route("/documents/add", methods=["GET", "POST"])
@login_required
def admin_documents_add():
    form = DocumentForm()
    form.category_id.choices = [
        (c.id, c.name)
        for c in Category.query.order_by(Category.sort_order).all()
    ]

    if form.validate_on_submit():
        if not form.file.data or not allowed_file(
            form.file.data.filename, current_app.config["ALLOWED_DOC_EXT"]
        ):
            flash(
                "Недопустимый формат файла. Допускаются: "
                + ", ".join(sorted(current_app.config["ALLOWED_DOC_EXT"])),
                "danger",
            )
            return render_template(
                "admin/document_form.html", form=form, title="Загрузка документа"
            )

        file_size = 0
        file_path = save_file(form.file.data, "docs")
        full_path = os.path.join(current_app.config["UPLOAD_FOLDER"], file_path)
        if os.path.exists(full_path):
            file_size = os.path.getsize(full_path)

        doc = Document(
            title=form.title.data.strip(),
            file_path=file_path,
            file_size=file_size,
            category_id=form.category_id.data,
            author_id=current_user.id,
            is_active=form.is_active.data,
        )
        db.session.add(doc)
        db.session.commit()
        flash("Документ успешно загружен", "success")
        return redirect(url_for("admin.admin_documents"))

    return render_template("admin/document_form.html", form=form, title="Загрузка документа")


@bp.route("/documents/delete/<int:doc_id>", methods=["POST"])
@login_required
def admin_documents_delete(doc_id):
    doc = Document.query.get_or_404(doc_id)
    if doc.file_path:
        full_path = os.path.join(
            current_app.config["UPLOAD_FOLDER"], "docs", doc.file_path
        )
        if os.path.exists(full_path):
            os.remove(full_path)
    db.session.delete(doc)
    db.session.commit()
    flash("Документ удалён", "info")
    return redirect(url_for("admin.admin_documents"))


# ─────────────────────── Feedback ───────────────────────

@bp.route("/feedback")
@login_required
def admin_feedback():
    status_filter = request.args.get("status", "")
    query = Feedback.query
    if status_filter:
        query = query.filter_by(status=status_filter)
    feedback_list = query.order_by(Feedback.created_at.desc()).all()
    return render_template(
        "admin/feedback.html",
        feedback_list=feedback_list,
        status_filter=status_filter,
    )


@bp.route("/feedback/<int:fb_id>", methods=["GET", "POST"])
@login_required
def admin_feedback_detail(fb_id):
    fb = Feedback.query.get_or_404(fb_id)
    form = AnswerForm()

    if form.validate_on_submit():
        fb.answer = form.answer.data.strip()
        fb.status = form.status.data
        fb.answered_at = datetime.utcnow()
        db.session.commit()
        flash("Ответ сохранён", "success")
        return redirect(url_for("admin.admin_feedback_detail", fb_id=fb_id))

    form.answer.data = fb.answer or ""
    form.status.data = fb.status
    return render_template("admin/feedback_detail.html", feedback=fb, form=form)


# ─────────────────────── Pages ───────────────────────

@bp.route("/pages")
@login_required
def admin_pages():
    pages = Page.query.order_by(Page.slug).all()
    return render_template("admin/pages.html", pages=pages)


@bp.route("/pages/edit/<int:page_id>", methods=["GET", "POST"])
@login_required
def admin_pages_edit(page_id):
    page = Page.query.get_or_404(page_id)
    form = PageForm(obj=page)

    if form.validate_on_submit():
        page.title = form.title.data.strip()
        page.content = form.content.data
        page.updated_at = datetime.utcnow()
        db.session.commit()
        flash("Страница обновлена", "success")
        return redirect(url_for("admin.admin_pages"))

    return render_template(
        "admin/page_form.html",
        form=form,
        title=f"Редактирование: {page.title}",
        page=page,
    )


@bp.route("/pages/add", methods=["GET", "POST"])
@login_required
def admin_pages_add():
    form = PageForm()

    if form.validate_on_submit():
        slug = re.sub(
            r"[^a-z0-9_-]",
            "",
            form.title.data.strip().lower().replace(" ", "_"),
        )[:100]
        page = Page(
            slug=slug,
            title=form.title.data.strip(),
            content=form.content.data,
        )
        db.session.add(page)
        db.session.commit()
        flash("Страница создана", "success")
        return redirect(url_for("admin.admin_pages"))

    return render_template("admin/page_form.html", form=form, title="Создание страницы")


# ─────────────────────── Employees ───────────────────────

@bp.route("/employees")
@login_required
def admin_employees():
    employees = Employee.query.order_by(Employee.sort_order).all()
    return render_template("admin/employees.html", employees=employees)


@bp.route("/employees/add", methods=["GET", "POST"])
@login_required
def admin_employees_add():
    form = EmployeeForm()
    if form.validate_on_submit():
        photo_path = None
        if form.photo.data and allowed_file(
            form.photo.data.filename, current_app.config["ALLOWED_IMAGE_EXT"]
        ):
            photo_path = save_file(form.photo.data, "images")

        emp = Employee(
            full_name=form.full_name.data.strip(),
            position=form.position.data.strip(),
            phone=(form.phone.data or "").strip(),
            reception_hours=(form.reception_hours.data or "").strip(),
            photo=photo_path,
            sort_order=form.sort_order.data or 0,
            is_active=form.is_active.data,
        )
        db.session.add(emp)
        db.session.commit()
        flash("Сотрудник добавлен", "success")
        return redirect(url_for("admin.admin_employees"))

    return render_template(
        "admin/employee_form.html", form=form, title="Добавление сотрудника"
    )


@bp.route("/employees/edit/<int:emp_id>", methods=["GET", "POST"])
@login_required
def admin_employees_edit(emp_id):
    emp = Employee.query.get_or_404(emp_id)
    form = EmployeeForm(obj=emp)

    if request.method == "GET":
        form.is_active.data = emp.is_active

    if form.validate_on_submit():
        if form.photo.data and allowed_file(
            form.photo.data.filename, current_app.config["ALLOWED_IMAGE_EXT"]
        ):
            new_path = save_file(form.photo.data, "images")
            if emp.photo:
                delete_file(emp.photo)
            emp.photo = new_path

        emp.full_name = form.full_name.data.strip()
        emp.position = form.position.data.strip()
        emp.phone = form.phone.data.strip()
        emp.reception_hours = form.reception_hours.data.strip()
        emp.sort_order = form.sort_order.data or 0
        emp.is_active = form.is_active.data
        db.session.commit()
        flash("Сотрудник обновлён", "success")
        return redirect(url_for("admin.admin_employees"))

    return render_template(
        "admin/employee_form.html",
        form=form,
        title="Редактирование сотрудника",
        employee=emp,
    )


@bp.route("/employees/delete/<int:emp_id>", methods=["POST"])
@login_required
def admin_employees_delete(emp_id):
    emp = Employee.query.get_or_404(emp_id)
    emp.is_active = False
    db.session.commit()
    flash("Сотрудник скрыт", "info")
    return redirect(url_for("admin.admin_employees"))


# ─────────────────────── Categories ───────────────────────

@bp.route("/categories")
@login_required
def admin_categories():
    categories = (
        Category.query.filter_by(parent_id=None)
        .order_by(Category.sort_order)
        .all()
    )
    return render_template("admin/categories.html", categories=categories)


@bp.route("/categories/add", methods=["GET", "POST"])
@login_required
def admin_categories_add():
    form = CategoryForm()
    form.parent_id.choices = [(0, "— Нет —")] + [
        (c.id, c.name)
        for c in Category.query.filter_by(parent_id=None).all()
    ]

    if form.validate_on_submit():
        parent_id = form.parent_id.data if form.parent_id.data != 0 else None
        cat = Category(
            name=form.name.data.strip(),
            parent_id=parent_id,
            sort_order=form.sort_order.data or 0,
        )
        db.session.add(cat)
        db.session.commit()
        flash("Категория добавлена", "success")
        return redirect(url_for("admin.admin_categories"))

    return render_template(
        "admin/category_form.html", form=form, title="Добавление категории"
    )


@bp.route("/categories/delete/<int:cat_id>", methods=["POST"])
@login_required
def admin_categories_delete(cat_id):
    cat = Category.query.get_or_404(cat_id)
    if cat.documents.count() > 0:
        flash("Нельзя удалить категорию с документами", "danger")
    else:
        db.session.delete(cat)
        db.session.commit()
        flash("Категория удалена", "info")
    return redirect(url_for("admin.admin_categories"))


# ─────────────────────── Settings ───────────────────────

@bp.route("/settings", methods=["GET", "POST"])
@login_required
def admin_settings():
    form = SettingsForm()
    if request.method == "GET":
        settings = get_settings()
        form.site_name.data = settings.get("site_name", "")
        form.phone.data = settings.get("phone", "")
        form.email.data = settings.get("email", "")
        form.address.data = settings.get("address", "")
        form.footer_text.data = settings.get("footer_text", "")

    if form.validate_on_submit():
        pairs = [
            ("site_name", form.site_name),
            ("phone", form.phone),
            ("email", form.email),
            ("address", form.address),
            ("footer_text", form.footer_text),
        ]
        for key, field in pairs:
            setting = Settings.query.filter_by(key=key).first()
            if setting:
                setting.value = field.data
            else:
                db.session.add(Settings(key=key, value=field.data))
        db.session.commit()
        flash("Настройки сохранены", "success")
        return redirect(url_for("admin.admin_settings"))

    return render_template("admin/settings.html", form=form)


# ─────────────────────── File upload (TinyMCE etc.) ───────────────────────

@bp.route("/upload_image", methods=["POST"])
@login_required
def admin_upload_image():
    if "file" not in request.files:
        return jsonify({"error": "Нет файла"}), 400
    file = request.files["file"]
    if not allowed_file(file.filename, current_app.config["ALLOWED_IMAGE_EXT"]):
        return jsonify({"error": "Недопустимый формат"}), 400
    path = save_file(file, "images")
    return jsonify({"location": url_for("public.uploaded_image", filename=path)})


# ─────────────────────── Public static files from uploads ───────────────────────

@bp.route("/uploads/images/<path:filename>")
def uploaded_image(filename):
    return send_from_directory(
        os.path.join(current_app.config["UPLOAD_FOLDER"], "images"), filename
    )
