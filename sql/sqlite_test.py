import sqlite3

connection = sqlite3.connect('warehouse.db')
cursor = connection.cursor()

# создаем таблицу
cursor.execute("""
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY,
        name TEXT,
        price INTEGER,
        quantity INTEGER,
        sum_price INTEGER
    )
""")

# добавляем в нее данные
cursor.execute("""
    INSERT INTO products (name , price, quantity, sum_price)
    VALUES ('Mouse', 1000, 10, 10000)
""")

connection.commit()

connection.close()

print("Таблица успешно создана, изменения добавлены")
