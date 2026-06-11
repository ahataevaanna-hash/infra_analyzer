FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV PIP_NO_CACHE_DIR=1

WORKDIR /app

# Устанавливаем системные зависимости для psycopg и компиляции (если потребуется)
RUN apt-get update && \
    apt-get install -y --no-install-recommends gcc libpq-dev && \
    rm -rf /var/lib/apt/lists/*

# Копируем и устанавливаем зависимости
COPY requirements.txt /app/requirements.txt
RUN pip install --upgrade pip && \
    pip install -r /app/requirements.txt

# Копируем код приложения (из lab8_crud/app) в /app/app
COPY lab8_crud/app /app/app

# Копируем Alembic миграции (из alembic_lab7/migrations) в /app/migrations
COPY alembic_lab7/migrations /app/migrations

# Копируем alembic.ini (из alembic_lab7)
COPY alembic_lab7/alembic.ini /app/alembic.ini

EXPOSE 8000

# Команда запуска (миграции и сервер) будет переопределена в docker-compose
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]