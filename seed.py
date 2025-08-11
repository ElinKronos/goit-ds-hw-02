
import faker
from random import randint, choice
import sqlite3

USERS_COUNT = 5
TASKS_COUNT = 15
STATUSES = ["new", "in progress", "completed"]

def generate_fake_data(users_count, tasks_count, statuses) -> tuple:
    fake_users = [] # тут зберігатимемо користувачів
    fake_emails = [] # тут зберігатимемо emails
    fake_tasks = [] # тут зберігатимемо завдання
    fake_descriptions = [] #тут зберігатимемо описи завдань

    fake = faker.Faker()

# Згенеруємо users_count кількість користувачів
    for _ in range(users_count):
        fake_users.append(fake.unique.name())

# Згенеруємо users_count кількість emails
    for _ in range(users_count):
        fake_emails.append(fake.unique.email())

# Згенеруємо tasks_count завдань
    for _ in range(tasks_count):
        fake_tasks.append(fake.catch_phrase())

# Згенеруємо tasks_count описів до завдань
    for _ in range(tasks_count):
        fake_descriptions.append(fake.paragraph(nb_sentences=3))

    return fake_users, fake_emails, fake_tasks, fake_descriptions, statuses

def prepare_data(users, emails, tasks, descriptions, statuses) -> tuple:

    # готуємо список кортежів користувачів та їхніх електронних адрес
    for_users = []

    for user, email in zip(users, emails):
        for_users.append((user, email))

    # готуємо список кортежів завдань та їхніх описів
    for_tasks = []

    for task, description in zip(tasks, descriptions):
        for_tasks.append((task, description, randint(1, len(statuses)), randint(1, USERS_COUNT)))

    return for_users, for_tasks, statuses

def insert_data_to_db(users, tasks, statuses) -> None:
# Створимо з'єднання з нашою БД та отримаємо об'єкт курсора для маніпуляцій з даними

    with sqlite3.connect('tasks.db') as con:

        cur = con.cursor()

    # Вставляємо дані про статуси

        sql_to_statuses = """INSERT INTO status(name) VALUES (?)"""

        cur.executemany(sql_to_statuses, [(s,) for s in statuses])

    # Вставляємо дані про користувачів
        sql_to_users = """INSERT INTO users(fullname, email) VALUES (?, ?)"""

        cur.executemany(sql_to_users, users)

    # Далі вставляємо дані про завдання

        sql_to_tasks = """INSERT INTO tasks(title, description, status_id, user_id) VALUES (?, ?, ?, ?)"""

        cur.executemany(sql_to_tasks, tasks)

    # Фіксуємо наші зміни в БД

        con.commit()

if __name__ == "__main__":
    users, tasks, statuses = prepare_data(*generate_fake_data(USERS_COUNT, TASKS_COUNT, STATUSES))
    insert_data_to_db(users, tasks, statuses)

