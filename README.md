# Me-API Playground (Backend Assessment)

A simple FastAPI + SQLite project that exposes my profile information via a REST API and a minimal frontend.

---

## 🚀 Features
- CRUD API for my profile:
  - Name, Email, Education, Skills, Projects, Work, Links (GitHub, LinkedIn, Portfolio)
- Query endpoints:
  - `/projects?skill=python` → filter projects by skill
  - `/skills/top` → list all skills
  - `/search?q=xyz` → search in profile
- Health check: `/health`
- Minimal frontend (`frontend/index.html`)
- SQLite database with my real data

---

## 🛠 Tech Stack
- **Backend**: Python, FastAPI
- **Database**: SQLite (SQLAlchemy ORM)
- **Frontend**: HTML + Java
