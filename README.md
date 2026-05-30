"# rick-and-morty" 
# 1. Створення віртуального середовища
python -m venv venv

# 2. Активація (для Windows)
venv\Scripts\activate

# 3. Встановлення залежностей
pip install -r requirements.txt

# 4. Create new Postgres DB & USER

# 5. Copy .env.sample -> .env and populate

# 4. Міграції (для вашої нової бази PostgreSQL)
python manage.py migrate

# 5. Запуск Redis (якщо контейнер ще не запущено)
docker run -d -p 6379:6379 redis

# 6. Запуск Celery Worker (з прапорцем -P solo для Windows)
celery -A rick_and_morty_api worker -l INFO -P solo

# 7. Запуск Celery Beat (у новому терміналі)
celery -A rick_and_morty_api beat -l INFO --scheduler django_celery_beat.schedulers:DatabaseScheduler

# 8. Запуск Django серверу (у новому терміналі)
python manage.py runserver
