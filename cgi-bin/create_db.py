import sqlite3

connection = sqlite3.connect("data.db")

cursor = connection.cursor()

# создание таблицы
sql = """
    CREATE TABLE IF NOT EXISTS product(
        id INTEGER PRIMARY KEY autoincrement,
        name TEXT NOT NULL,
        price INTEGER,
        comment TEXT
    );
"""

cursor.execute(sql)

cursor.execute('INSERT INTO product(name, price) VALUES("Брюки", 8000);')
cursor.execute('INSERT INTO product(name, price) VALUES("Футболка", 3000);')
cursor.execute('INSERT INTO product(name, price) VALUES("Лонгслив", 6000);')
cursor.execute('INSERT INTO product(name, price) VALUES("Пуховик", 12000);')
cursor.execute('INSERT INTO product(name, price) VALUES("Кроссовки", 9200);')

connection.commit() # подтвердить изменения

connection.close()