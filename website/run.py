"""
Информационная интернет-платформа для Администрации
сельского поселения Дубовый Умёт.

Запуск:
    cd website
    pip install -r requirements.txt
    python run.py
"""
from app import create_app
from app.extensions import db
from app.seed import seed

app = create_app()


if __name__ == "__main__":
    with app.app_context():
        seed()
    print("\n🚀 Сайт запущен: http://127.0.0.1:5000")
    print("📋 Админ-панель: http://127.0.0.1:5000/admin/login")
    print("👤 admin / admin123      — администратор")
    print("👤 editor / editor123    — редактор\n")
    app.run(debug=True, host="0.0.0.0", port=5000)
