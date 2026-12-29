
# Базовий образ Python
FROM python:3.14-slim

# Забороняємо створення файлів .pyc
ENV PYTHONDONTWRITEBYTECODE=1

# Виведення логів без буферизації
ENV PYTHONUNBUFFERED=1

# Робоча директорія всередині контейнера
WORKDIR /app

# Копіюємо файл залежностей
COPY requirements.txt .

# Встановлюємо необхідні бібліотеки
RUN pip install --no-cache-dir -r requirements.txt

# Копіюємо файли проєкту
COPY . .

# Вказуємо порт програми
EXPOSE 8000

# Запускаємо REST API через Gunicorn
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "1", "--access-logfile", "-", "app:app"]
