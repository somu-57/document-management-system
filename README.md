# Document Management System (Production Ready)

A full-featured, secure, and scalable Document Management System built with Flask.

## Features

- User authentication (Register/Login/Logout)
- Document upload with metadata
- Search & Filter documents
- Download & Delete documents
- Role-based access (Admin/User)
- File type validation & size limits
- Secure file storage
- Responsive Bootstrap UI
- Docker support
- Environment-based configuration
- Logging & Error handling

## Tech Stack

- **Backend**: Flask + Flask-Login + Flask-WTF
- **Database**: PostgreSQL (production) / SQLite (dev)
- **ORM**: SQLAlchemy
- **Frontend**: Bootstrap 5 + Jinja2
- **Deployment**: Docker + Gunicorn + Nginx

## Quick Start

```bash
# Clone the repo
git clone https://github.com/somu-57/document-management-system.git
cd document-management-system

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set environment variables
cp .env.example .env
# Edit .env with your settings

# Run migrations & start
flask db init
flask db migrate
flask db upgrade
flask run
```

## Docker Deployment

```bash
docker-compose up --build
```

## Production Setup

See `docs/deployment.md` for detailed production deployment guide.