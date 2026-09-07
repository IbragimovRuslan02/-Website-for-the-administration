# 🏛 Информационная интернет-платформа администрации с.п. Дубовый Умёт

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0.3-black?logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.x-red?logo=sqlalchemy&logoColor=white)](https://www.sqlalchemy.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)
[![Diploma Project](https://img.shields.io/badge/Type-Diploma%20Project-success)](#-о-проекте)

> **RU** — Официальный сайт администрации сельского поселения Дубовый Умёт (Волжский район, Самарская область).  
> **EN** — Official website of the rural settlement administration of Dubovy Umyot (Volzhsky district, Samara region).

<p align="center">
  <a href="https://github.com/IbragimovRuslan02/-Website-for-the-administration/actions/workflows/ci.yml"><img src="https://github.com/IbragimovRuslan02/-Website-for-the-administration/actions/workflows/ci.yml/badge.svg" alt="CI Status"></a>
  <a href="https://github.com/IbragimovRuslan02/-Website-for-the-administration/releases"><img src="https://img.shields.io/github/v/release/IbragimovRuslan02/-Website-for-the-administration" alt="Latest Release"></a>
  <a href="https://github.com/IbragimovRuslan02/-Website-for-the-administration/commits/main"><img src="https://img.shields.io/github/last-commit/IbragimovRuslan02/-Website-for-the-administration" alt="Last commit"></a>
</p>

Включает публичный сайт, админ-панель, модуль обращений граждан, новостную ленту, каталог документов и поиск.  
**English version below** ⬇️

</div>

---

## 📑 Содержание / Table of Contents

- [🇷🇺 Русский](#-русский)
  - [О проекте](#-о-проекте)
  - [Стек](#-стек)
  - [Структура проекта](#-структура-проекта)
  - [Быстрый старт](#-быстрый-старт)
  - [Конфигурация](#-конфигурация)
  - [Команды](#-команды)
  - [Развёртывание](#-развёртывание)
  - [Автор](#-автор)
- [🇬🇧 English](#-english)
  - [About](#-about)
  - [Tech Stack](#-tech-stack)
  - [Project Structure](#-project-structure)
  - [Quick Start](#-quick-start)
  - [Configuration](#-configuration-1)
  - [Commands](#-commands-1)
  - [Deployment](#-deployment)
  - [Author](#-author-1)
- [📄 Лицензия / License](#-лицензия--license)

---

## 🇷🇺 Русский

### 📖 О проекте

**Информационная интернет-платформа администрации сельского поселения Дубовый Умёт** — это веб-приложение, разработанное в рамках дипломного проекта по направлению **«09.03.03 Прикладная информатика»**.

**Цели проекта:**
- Повышение открытости и доступности информации о деятельности администрации
- Обеспечение канала обратной связи с жителями
- Публикация нормативно-правовых актов и официальных документов
- Информирование жителей о новостях и событиях поселения

**Возможности:**

| Публичная часть | Админ-панель |
|-----------------|--------------|
| 🏠 Главная страница с последними новостями | 🔐 Авторизация с разделением ролей (admin / editor) |
| 📰 Лента новостей с детальными страницами | 📝 CRUD для новостей с загрузкой изображений |
| 📄 Каталог документов с категориями и поиском | 📂 Управление категориями и документами |
| 👥 Список сотрудников администрации | 👥 Управление сотрудниками (CRUD) |
| 📬 Форма обращений граждан (с защитой от спама) | 💬 Обработка обращений граждан (новые / в работе / выполнено) |
| 🔍 Полнотекстовый поиск по сайту | 📄 Управление статическими страницами |
| 🗺 Карта сайта, контакты, услуги | ⚙️ Гибкие настройки сайта |

### 🛠 Стек

- **Backend:** Python 3.10+, Flask 3, Flask-SQLAlchemy, Flask-Login, Flask-WTF
- **База данных:** SQLite (по умолчанию), легко переключается на PostgreSQL/MySQL
- **Шаблоны:** Jinja2
- **Frontend:** HTML5, CSS3, ванильный JavaScript (адаптивная вёрстка)
- **Безопасность:** CSRF-токены, хеширование паролей (pbkdf2:sha256), разграничение ролей

### 📁 Структура проекта

```
-Website-for-the-administration/
├── website/                       # Основной код приложения
│   ├── app/                       # Пакет приложения
│   │   ├── __init__.py            #   Application factory
│   │   ├── config.py              #   Конфигурация (dev/prod)
│   │   ├── extensions.py          #   Flask-расширения
│   │   ├── models.py              #   SQLAlchemy-модели
│   │   ├── forms.py               #   WTForms-формы
│   │   ├── utils.py               #   Утилиты + декораторы
│   │   ├── filters.py             #   Jinja-фильтры
│   │   ├── errors.py              #   Обработчики 404/500
│   │   ├── seed.py                #   Начальные данные
│   │   └── blueprints/            #   Маршруты
│   │       ├── public.py          #     Публичные
│   │       └── admin.py           #     Админ-панель
│   ├── templates/                 # Jinja2-шаблоны
│   ├── static/                    # CSS, JS, изображения
│   ├── instance/                  # БД SQLite (создаётся автоматически)
│   ├── requirements.txt
│   └── run.py                     # Точка входа
├── .env.example
├── .gitignore
├── LICENSE
└── README.md
```

### 🚀 Быстрый старт

#### 1. Клонирование
```bash
git clone https://github.com/IbragimovRuslan02/-Website-for-the-administration.git
cd -Website-for-the-administration/website
```

#### 2. Виртуальное окружение
```bash
python -m venv venv

# Linux / macOS
source venv/bin/activate

# Windows
venv\Scripts\activate
```

#### 3. Установка зависимостей
```bash
pip install -r requirements.txt
```

#### 4. Настройка окружения (опционально)
```bash
cp .env.example .env
# Отредактируйте .env — укажите SECRET_KEY, пароли и т.д.
```

#### 5. Запуск
```bash
python run.py
```

Откройте в браузере:
- 🌐 **Сайт:** http://127.0.0.1:5000
- 🔐 **Админ-панель:** http://127.0.0.1:5000/admin/login
  - Логин: `admin` / Пароль: `admin123`
  - Логин: `editor` / Пароль: `editor123`

> ⚠️ **Обязательно смените пароли администратора перед публикацией!**

### ⚙️ Конфигурация

Переменные окружения (см. `.env.example`):

| Переменная | Назначение | По умолчанию |
|------------|------------|--------------|
| `FLASK_ENV` | Окружение (`development` / `production`) | `development` |
| `SECRET_KEY` | Секретный ключ Flask (для сессий/CSRF) | случайный |
| `DATABASE_URL` | URI базы данных | SQLite в `instance/` |
| `UPLOAD_FOLDER` | Папка для загрузок | `uploads/` |
| `ADMIN_USERNAME` | Логин администратора | `admin` |
| `ADMIN_PASSWORD` | Пароль администратора | `admin123` |

### 💻 Команды

```bash
# Запуск в режиме разработки
python run.py

# Запуск через Flask CLI
export FLASK_APP=run.py
flask run

# Запуск на конкретном порту
flask run --host=0.0.0.0 --port=8080
```

### 🌐 Развёртывание

#### Production на Gunicorn + Nginx
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 "run:app"
```

#### Docker (пример)
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY website/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY website/ .
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:8000", "run:app"]
```

Для production рекомендуется:
- Заменить SQLite на PostgreSQL
- Установить `SECRET_KEY` через переменные окружения
- Настроить HTTPS (Let's Encrypt)
- Включить логирование и мониторинг

### 👤 Автор

**Ибрагимов Руслан Дурмишханович**  
📧 Через GitHub: [@IbragimovRuslan02](https://github.com/IbragimovRuslan02)

Дипломный проект, 2025–2026

---

## 🇬🇧 English

### 📖 About

**Information Web Platform of the Dubovy Umyot Rural Settlement Administration** is a web application developed as a diploma project for the **«09.03.03 Applied Informatics»** degree program.

**Project goals:**
- Increase transparency and accessibility of administration information
- Provide a feedback channel for residents
- Publish regulations and official documents
- Inform residents about news and events of the settlement

**Features:**

| Public part | Admin panel |
|-------------|-------------|
| 🏠 Homepage with latest news | 🔐 Role-based authentication (admin / editor) |
| 📰 News feed with detail pages | 📝 News CRUD with image uploads |
| 📄 Document catalog with categories & search | 📂 Categories & documents management |
| 👥 Administration staff list | 👥 Staff management (CRUD) |
| 📬 Citizen feedback form (with anti-spam) | 💬 Feedback processing (new / in progress / done) |
| 🔍 Full-text site search | 📄 Static pages management |
| 🗺 Sitemap, contacts, services | ⚙️ Flexible site settings |

### 🛠 Tech Stack

- **Backend:** Python 3.10+, Flask 3, Flask-SQLAlchemy, Flask-Login, Flask-WTF
- **Database:** SQLite (default), easy switch to PostgreSQL/MySQL
- **Templates:** Jinja2
- **Frontend:** HTML5, CSS3, vanilla JavaScript (responsive layout)
- **Security:** CSRF tokens, password hashing (pbkdf2:sha256), role-based access

### 📁 Project Structure

```
-Website-for-the-administration/
├── website/                       # Application code
│   ├── app/                       # App package
│   │   ├── __init__.py            #   Application factory
│   │   ├── config.py              #   Configuration (dev/prod)
│   │   ├── extensions.py          #   Flask extensions
│   │   ├── models.py              #   SQLAlchemy models
│   │   ├── forms.py               #   WTForms forms
│   │   ├── utils.py               #   Utilities & decorators
│   │   ├── filters.py             #   Jinja filters
│   │   ├── errors.py              #   404/500 handlers
│   │   ├── seed.py                #   Seed data
│   │   └── blueprints/            #   Routes
│   │       ├── public.py          #     Public routes
│   │       └── admin.py           #     Admin panel
│   ├── templates/                 # Jinja2 templates
│   ├── static/                    # CSS, JS, images
│   ├── instance/                  # SQLite DB (auto-created)
│   ├── requirements.txt
│   └── run.py                     # Entry point
├── .env.example
├── .gitignore
├── LICENSE
└── README.md
```

### 🚀 Quick Start

#### 1. Clone
```bash
git clone https://github.com/IbragimovRuslan02/-Website-for-the-administration.git
cd -Website-for-the-administration/website
```

#### 2. Virtual environment
```bash
python -m venv venv

# Linux / macOS
source venv/bin/activate

# Windows
venv\Scripts\activate
```

#### 3. Install dependencies
```bash
pip install -r requirements.txt
```

#### 4. Environment setup (optional)
```bash
cp .env.example .env
# Edit .env — set SECRET_KEY, passwords, etc.
```

#### 5. Run
```bash
python run.py
```

Open in browser:
- 🌐 **Site:** http://127.0.0.1:5000
- 🔐 **Admin panel:** http://127.0.0.1:5000/admin/login
  - Login: `admin` / Password: `admin123`
  - Login: `editor` / Password: `editor123`

> ⚠️ **Change admin passwords before deploying to production!**

### ⚙️ Configuration

Environment variables (see `.env.example`):

| Variable | Purpose | Default |
|----------|---------|---------|
| `FLASK_ENV` | Environment (`development` / `production`) | `development` |
| `SECRET_KEY` | Flask secret key (sessions/CSRF) | random |
| `DATABASE_URL` | Database URI | SQLite in `instance/` |
| `UPLOAD_FOLDER` | Uploads folder | `uploads/` |
| `ADMIN_USERNAME` | Admin login | `admin` |
| `ADMIN_PASSWORD` | Admin password | `admin123` |

### 💻 Commands

```bash
# Development server
python run.py

# Flask CLI
export FLASK_APP=run.py
flask run

# Custom host/port
flask run --host=0.0.0.0 --port=8080
```

### 🌐 Deployment

#### Production with Gunicorn + Nginx
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 "run:app"
```

#### Docker (example)
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY website/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY website/ .
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:8000", "run:app"]
```

For production we recommend:
- Switch from SQLite to PostgreSQL
- Set `SECRET_KEY` via environment variables
- Configure HTTPS (Let's Encrypt)
- Enable logging and monitoring

### 👤 Author

**Ibragimov Ruslan Durmishkhanovich**  
📧 Via GitHub: [@IbragimovRuslan02](https://github.com/IbragimovRuslan02)

Diploma project, 2025–2026

---

## 📄 Лицензия / License

Проект распространяется под лицензией **MIT**. Подробнее — в файле [LICENSE](./LICENSE).  
This project is licensed under the **MIT License** — see the [LICENSE](./LICENSE) file for details.

---

<div align="center">

**⭐ Если проект оказался полезен — поставьте звезду на GitHub! / If this project was useful, please star it on GitHub! ⭐**

</div>
