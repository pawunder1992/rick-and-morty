[//]: # ("# rick-and-morty" )

[//]: # (# 1. Створення віртуального середовища)

[//]: # (python -m venv venv)

[//]: # ()
[//]: # (# 2. Активація &#40;для Windows&#41;)

[//]: # (venv\Scripts\activate)

[//]: # ()
[//]: # (# 3. Встановлення залежностей)

[//]: # (pip install -r requirements.txt)

[//]: # (# 4. Create new Postgres DB & USER)

# 5. Copy .env.sample -> .env and populate with all required data

[//]: # (# 4. Міграції &#40;для вашої нової бази PostgreSQL&#41;)

[//]: # (python manage.py migrate)

[//]: # ()
[//]: # (# 5. Запуск Redis &#40;якщо контейнер ще не запущено&#41;)

[//]: # (docker run -d -p 6379:6379 redis)

[//]: # ()
[//]: # (# 6. Запуск Celery Worker &#40;з прапорцем -P solo для Windows&#41;)

[//]: # (celery -A rick_and_morty_api worker -l INFO -P solo)

[//]: # ()
[//]: # (# 7. Запуск Celery Beat &#40;у новому терміналі&#41;)

[//]: # (celery -A rick_and_morty_api beat -l INFO --scheduler django_celery_beat.schedulers:DatabaseScheduler)
    'docker-compose up --build'

# 8. Create admin User & Create schedule for running sync in db
    docker compose exec web python manage.py createsuperuser
[//]: # (# 8. Запуск Django серверу &#40;у новому терміналі&#41;)

[//]: # (python manage.py runserver)
