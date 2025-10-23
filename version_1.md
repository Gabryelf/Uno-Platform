# 🐍 Flask Docker Учебный проект

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-2.3.3-green.svg)](https://flask.palletsprojects.com/)
[![Docker](https://img.shields.io/badge/Docker-Ready-blue.svg)](https://docker.com)

Учебный проект, демонстрирующий создание веб-приложения на Flask с использованием ООП, шаблонов Jinja2 и контейнеризации в Docker.

## 📋 Оглавление

- [Концепция и терминология](#-концепция-и-терминология)
- [Структура проекта](#-структура-проекта)
- [Установка и запуск](#-установка-и-запуск)
- [API Endpoints](#-api-endpoints)
- [Разработка](#-разработка)

## 🎯 Концепция и терминология

### 🐍 Flask
**Микрофреймворк** на Python для создания веб-приложений. "Микро" означает, что он предоставляет только базовые функции, но его можно расширять множеством плагинов. Идеален для обучения из-за простоты.

### 🔧 Backend (бэкенд)
"Мозги" приложения, работающие на сервере. Он обрабатывает логику, работает с базами данных и предоставляет данные (часто в формате JSON) для Frontend.

### 🎨 Frontend (фронтенд)
"Лицо" приложения, то, что видит пользователь в браузере (HTML, CSS, JavaScript). В нашем случае мы используем простые HTML-шаблоны, которые генерирует Flask.

### 🏗️ ООП (Объектно-Ориентированное Программирование)
Подход, при котором программа строится вокруг объектов, содержащих данные (атрибуты) и методы (функции). Мы создали класс для нашего сервера, чтобы инкапсулировать его логику.

### 🐳 Docker
Технология "контейнеризации". Позволяет упаковать приложение со всеми его зависимостями (Python, библиотеки, код) в изолированную среду — контейнер. Это гарантирует, что приложение будет работать одинаково на любой машине.

## 📁 Структура проекта
flask_docker_tutorial/
├── 📄 app.py # Основной файл приложения
├── 📄 requirements.txt # Зависимости Python
├── 📄 Dockerfile # Конфигурация Docker
└── 📁 templates/ # HTML шаблоны
├── 📄 index.html # Главная страница
└── 📄 info.html # Страница с информацией

text

## 🚀 Установка и запуск

### Локальная установка

1. **Клонируйте репозиторий**
   ```bash
   git clone https://github.com/yourusername/flask_docker_tutorial.git
   cd flask_docker_tutorial
Создайте виртуальное окружение

bash
python -m venv venv
source venv/bin/activate  # Linux/MacOS
# или
venv\Scripts\activate     # Windows
Установите зависимости

bash
pip install -r requirements.txt
Запустите приложение

bash
python app.py
Откройте в браузере

text
http://localhost:5000
Запуск в Docker
Соберите Docker образ

bash
docker build -t flask-docker-app .
Запустите контейнер

bash
docker run -p 5000:5000 flask-docker-app
Откройте в браузере

text
http://localhost:5000
📡 API Endpoints
Метод	Endpoint	Описание
GET	/	Главная страница с приветствием
GET	/info	Страница с динамическими данными сервера
💻 Разработка
Основной код приложения (ООП стиль)
python
from flask import Flask, render_template
from datetime import datetime

class FlaskApp:
    def __init__(self):
        self.app = Flask(__name__)
        self._setup_routes()

    def _setup_routes(self):
        """Настройка маршрутов приложения"""
        self.app.add_url_rule('/', view_func=self.hello)
        self.app.add_url_rule('/info', view_func=self.info)

    def hello(self):
        """Главная страница"""
        return render_template('index.html')

    def info(self):
        """Страница с информацией сервера"""
        server_message = "Это данные, сгенерированные на Python-сервере."
        server_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        return render_template('info.html',
                               message=server_message,
                               current_time=server_time)

    def run(self, host='0.0.0.0', port=5000, debug=True):
        """Запуск сервера"""
        self.app.run(host=host, port=port, debug=debug)

if __name__ == '__main__':
    server = FlaskApp()
    server.run()
HTML шаблоны
templates/index.html

html
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <title>Мой первый Flask-сайт</title>
    <style>
        body { font-family: Arial, sans-serif; text-align: center; margin-top: 50px; }
        h1 { color: darkblue; }
    </style>
</head>
<body>
    <h1>Привет, это наш Frontend!</h1>
    <p>Сервер на Flask работает успешно.</p>
    <a href="/info">Перейти к информации сервера</a>
</body>
</html>
templates/info.html

html
<!DOCTYPE html>
<html>
<head>
    <title>Информация</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; }
        h1 { color: #2c3e50; }
        .info-box { 
            background: #f8f9fa; 
            padding: 20px; 
            border-radius: 8px; 
            margin: 20px 0; 
        }
    </style>
</head>
<body>
    <h1>📊 Динамические данные с сервера</h1>
    
    <div class="info-box">
        <p><strong>📝 Сообщение:</strong> {{ message }}</p>
        <p><strong>⏰ Текущее время сервера:</strong> {{ current_time }}</p>
    </div>
    
    <a href="/">← Вернуться на главную</a>
</body>
</html>
Файл зависимостей
requirements.txt

txt
Flask==2.3.3
Dockerfile
dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["python", "app.py"]
🛠 Технологии
Python 3.8+ - Основной язык программирования

Flask 2.3.3 - Веб-фреймворк

Jinja2 - Система шаблонов

Docker - Контейнеризация приложения

HTML/CSS - Фронтенд разметка и стили

📝 Лицензия
Этот проект лицензирован по лицензии MIT - смотрите файл LICENSE для деталей.

<div align="center">
⭐ Не забудьте поставить звезду, если проект был полезен!

</div> ```
Этот README.md включает:

🎨 Красивые badges (значки) в шапке

📋 Оглавление для удобной навигации

🎯 Визуально выделенные разделы с иконками

💻 Подсветку кода для разных языков

📱 Адаптивную структуру

🛠 Четкое описание технологий

🚀 Простые инструкции по установке и запуску

Файл готов к использованию на GitHub и будет хорошо смотреться в репозитории!


