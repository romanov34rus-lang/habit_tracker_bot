# 🎯 Habit Tracker Bot

**Telegram-бот для отслеживания привычек с REST API на FastAPI**

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-green.svg)](https://fastapi.tiangolo.com/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15-blue.svg)](https://www.postgresql.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## 📖 Описание

**Habit Tracker Bot** — полноценное приложение для управления привычками: Telegram-бот (интерфейс), FastAPI Backend (REST API) и Scheduler (авто-уведомления).

## ✨ Возможности

- ✅ Регистрация/вход через Telegram, JWT-аутентификация
- 📋 Создание/редактирование/удаление привычек
-  Индивидуальное время напоминаний
- 🔔 Автоматические уведомления каждую минуту
- 📊 Статистика (серии, % успешности)
- 🔐 Хеширование паролей (bcrypt)

## ️ Технологии

**Backend**: FastAPI 0.115+, SQLAlchemy 2.0, Alembic, Pydantic V2, python-jose, bcrypt  
**Bot**: pyTelegramBotAPI 4.22+, APScheduler 3.10+  
**DB**: PostgreSQL 15 (Docker)  
**Tests**: pytest 7.4+, httpx, pytest-cov

##  Быстрый старт

### 1. Установка зависимостей
```bash

python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

### 2. Настройка .env
```bash

cp .env.example .env
```
Заполните:
- BOT_TOKEN (получить у @BotFather)
- SECRET_KEY (сгенерировать: python -c "import secrets; print(secrets.token_urlsafe(32))")
- PostgreSQL настройки (USER, PASSWORD, SERVER, PORT, DB)
- API_URL=http://localhost:8000
- TIMEZONE=Europe/Moscow

### 3. Запуск PostgreSQL (Docker)
```bash

docker-compose up -d postgres
```

### 4. Миграции БД
```bash

cd backend && alembic upgrade head && cd ..
```

### 5. Запуск (3 терминала)
Терминал 1 — Backend:
```bash

uvicorn backend.main:app --reload
```
✅ Проверка: http://localhost:8000/docs

Терминал 2 — Бот:
```bash

python -m bot.main
```
✅ Проверка: напишите /start боту в Telegram

Терминал 3 — Scheduler:
```bash

python -m scheduler.main
```
✅ Проверка: в логах "Задача 'check_reminders' запланирована"


## 🐳 Docker

```bash

docker-compose up -d          # Запуск всех сервисов
docker-compose down           # Остановка
docker-compose down -v        # Остановка + удаление данных БД
```

