# SQLAlchemy Homework CLI

## Міграції

1. Ініціалізуйте БД через alembic (або вручну):
   - alembic upgrade head

## Наповнення БД

2. Заповніть БД випадковими даними:
   - python seed.py

## CRUD через CLI

3. Створити вчителя:

   - python main.py -a create -m Teacher -n "Boris Jonson"

4. Показати всіх вчителів:

   - python main.py -a list -m Teacher

5. Оновити вчителя:

   - python main.py -a update -m Teacher --id 3 -n "Andry Bezos"

6. Видалити вчителя:

   - python main.py -a remove -m Teacher --id 3

7. Аналогічно для Group, Subject, Student (див. --help)

## Вибірки

8. Для виконання вибірок використовуйте my_select.py та my_select_extra.py (функції select_1 ... select_12)

---

**SQLite використовується за замовчуванням. Для Postgres змініть DB_URL у файлах.**
