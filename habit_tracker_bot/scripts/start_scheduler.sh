#!/bin/bash

# Скрипт запуска планировщика задач

echo " Запуск планировщика задач..."

# Переход в директорию scheduler
cd "$(dirname "$0")/../scheduler" || exit

# Проверка наличия виртуального окружения
if [ ! -d ".venv" ]; then
    echo "️  Виртуальное окружение не найдено. Создаю..."
    python3 -m venv .venv
fi

# Активация виртуального окружения
source .venv/bin/activate

# Установка зависимостей
echo " Установка зависимостей..."
pip install -r requirements.txt

# Проверка наличия .env файла
if [ ! -f ".env" ]; then
    echo "⚠️  Файл .env не найден. Создаю из примера..."
    if [ -f ".env.example" ]; then
        cp .env.example .env
        echo "❗ Не забудьте заполнить .env файл!"
        exit 1
    else
        echo "❌ Файл .env.example не найден. Создайте .env файл вручную."
        exit 1
    fi
fi

# Запуск планировщика
echo "✅ Планировщик запущен!"
python main.py