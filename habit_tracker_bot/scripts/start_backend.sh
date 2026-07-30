#!/bin/bash

# Скрипт запуска backend (FastAPI)

echo "🚀 Запуск backend сервиса..."

# Переход в директорию backend
cd "$(dirname "$0")/../backend" || exit

# Проверка наличия виртуального окружения
if [ ! -d ".venv" ]; then
    echo "⚠️  Виртуальное окружение не найдено. Создаю..."
    python3 -m venv .venv
fi

# Активация виртуального окружения
source .venv/bin/activate

# Установка зависимостей
echo "📦 Установка зависимостей..."
pip install -r requirements.txt

# Применение миграций базы данных
echo "🗄️  Применение миграций базы данных..."
alembic upgrade head

# Запуск uvicorn
echo "✅ Backend запущен на http://localhost:8000"
echo "📖 Документация API: http://localhost:8000/docs"

# Запуск сервера
uvicorn main:app --host 0.0.0.0 --port 8000 --reload