команда для миграций внутри докера
docker compose exec app python manage.py migrate


посмотреть базу
Посмотреть запущенные контейнеры: docker ps
Зайти ВНУТРЬ контейнера с БД: docker exec -it postgres_db bash
Подключиться к PostgreSQL: psql -U user -d dbname
Посмотреть таблицы: \dt
Посмотреть структуру таблицы students: \d students или SELECT * FROM students;