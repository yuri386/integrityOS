import sqlite3

# подключаемся к базе
conn = sqlite3.connect("users.db")
cur = conn.cursor()

# показываем все таблицы
cur.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cur.fetchall()
print("Таблицы в базе:", tables)

# если таблица users есть — выводим все записи
try:
    cur.execute("SELECT * FROM users")
    rows = cur.fetchall()
    print("\nСодержимое таблицы users:")
    for row in rows:
        print(row)
except sqlite3.OperationalError:
    print("Таблица users ещё не создана или база пустая")

conn.close()


#что бы увидеть базу данных в powershell команду : python check_db.py
