"""Публичные маршруты сайта."""
from flask import (
    Blueprint, abort, render_template, request, send_from_directory
)
from sqlalchemy import or_

from ..extensions import db
from ..forms import FeedbackForm
from ..models import Category, Document, Feedback, News, Page

bp = Blueprint("public", __name__)


@bp.route("/")
def index():
    """Главная страница."""
    news_list = (
        News.query.filter_by(is_active=True)
        .order_by(News.created_at.desc())
        .limit(6)
        .all()
    )
    categories = (
        Category.query.filter_by(parent_id=None)
        .order_by(Category.sort_order)
        .all()
    )
    return render_template("index.html", news_list=news_list, categories=categories)


@bp.route("/about")
def about():
    page = Page.query.filter_by(slug="about").first_or_404()
    return render_template("page.html", page=page, active_menu="about")


@bp.route("/administration")
def administration():
    from ..models import Employee

    employees = (
        Employee.query.filter_by(is_active=True)
        .order_by(Employee.sort_order)
        .all()
    )
    page = Page.query.filter_by(slug="administration").first()
    return render_template(
        "administration.html",
        employees=employees,
        page=page,
        active_menu="administration",
    )


@bp.route("/documents")
def documents():
    cat_id = request.args.get("category", type=int)
    categories = (
        Category.query.filter_by(parent_id=None)
        .order_by(Category.sort_order)
        .all()
    )

    selected_category = None
    docs_query = Document.query.filter_by(is_active=True)

    if cat_id:
        selected_category = Category.query.get_or_404(cat_id)
        sub_ids = [c.id for c in selected_category.children]
        all_ids = [cat_id] + sub_ids
        docs_query = docs_query.filter(Document.category_id.in_(all_ids))

    documents_list = (
        docs_query.order_by(Document.created_at.desc())
        .paginate(
            page=request.args.get("page", 1, type=int),
            per_page=15,
            error_out=False,
        )
    )
    return render_template(
        "documents.html",
        categories=categories,
        selected_category=selected_category,
        documents=documents_list,
        active_menu="documents",
    )


@bp.route("/documents/download/<int:doc_id>")
def download_document(doc_id):
    from flask import current_app
    import os

    doc = Document.query.get_or_404(doc_id)
    upload_dir = os.path.join(current_app.config["UPLOAD_FOLDER"], "docs")
    return send_from_directory(
        upload_dir,
        doc.file_path,
        as_attachment=True,
        download_name=doc.title + os.path.splitext(doc.file_path)[1],
    )


@bp.route("/news")
def news():
    page = request.args.get("page", 1, type=int)
    news_list = (
        News.query.filter_by(is_active=True)
        .order_by(News.created_at.desc())
        .paginate(page=page, per_page=10, error_out=False)
    )
    return render_template("news.html", news_list=news_list, active_menu="news")


@bp.route("/news/<int:news_id>")
def news_detail(news_id):
    news_item = News.query.get_or_404(news_id)
    if not news_item.is_active:
        abort(404)
    prev_news = (
        News.query.filter(News.id < news_id, News.is_active == True)  # noqa: E712
        .order_by(News.id.desc())
        .first()
    )
    next_news = (
        News.query.filter(News.id > news_id, News.is_active == True)  # noqa: E712
        .order_by(News.id.asc())
        .first()
    )
    return render_template(
        "news_detail.html",
        news_item=news_item,
        prev_news=prev_news,
        next_news=next_news,
        active_menu="news",
    )


@bp.route("/feedback", methods=["GET", "POST"])
def feedback():
    form = FeedbackForm()
    success = False
    if form.validate_on_submit():
        fb = Feedback(
            full_name=form.full_name.data.strip(),
            email=form.email.data.strip(),
            phone=(form.phone.data or "").strip(),
            subject=form.subject.data.strip(),
            message=form.message.data.strip(),
            status="new",
        )
        db.session.add(fb)
        db.session.commit()
        success = True
        form = FeedbackForm()

    return render_template(
        "feedback.html", form=form, success=success, active_menu="feedback"
    )


@bp.route("/contacts")
def contacts():
    page = Page.query.filter_by(slug="contacts").first()
    return render_template("contacts.html", page=page, active_menu="contacts")


@bp.route("/services")
def services():
    page = Page.query.filter_by(slug="services").first()
    if not page:
        page = Page(
            slug="services",
            title="Муниципальные услуги",
            content="<p>Раздел находится в разработке.</p>",
        )
    return render_template("page.html", page=page, active_menu="services")


@bp.route("/search")
def search():
    query = request.args.get("q", "").strip()
    results = {"news": [], "documents": [], "pages": []}
    total = 0

    if query and len(query) >= 2:
        like_q = f"%{query}%"

        results["news"] = (
            News.query.filter(
                News.is_active == True,  # noqa: E712
                or_(News.title.ilike(like_q), News.content.ilike(like_q)),
            )
            .order_by(News.created_at.desc())
            .limit(20)
            .all()
        )
        results["documents"] = (
            Document.query.filter(
                Document.is_active == True,  # noqa: E712
                Document.title.ilike(like_q),
            )
            .order_by(Document.created_at.desc())
            .limit(20)
            .all()
        )
        results["pages"] = (
            Page.query.filter(
                or_(Page.title.ilike(like_q), Page.content.ilike(like_q))
            )
            .limit(20)
            .all()
        )
        total = (
            len(results["news"])
            + len(results["documents"])
            + len(results["pages"])
        )

    return render_template("search.html", query=query, results=results, total=total)


@bp.route("/sitemap")
def sitemap():
    return render_template("sitemap.html", active_menu="sitemap")


# ─────────────────────── Static from uploads (public) ───────────────────────

@bp.route("/uploads/<path:filename>")
def uploaded_file(filename):
    """Отдача произвольного файла из UPLOAD_FOLDER (для публичных ссылок)."""
    from flask import current_app
    return send_from_directory(current_app.config["UPLOAD_FOLDER"], filename)
