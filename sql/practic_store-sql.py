import sqlite3

connection = sqlite3.connect('store.db')
cursor = connection.cursor()


cursor.execute("""
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY,
        name TEXT,
        price INTEGER,
        quantity INTEGER )
""")

cursor.execute("DELETE FROM products")

cursor.execute(
    "INSERT INTO products (name, price, quantity) VALUES(?, ?, ?)",
    ("Mouse", 1200, 10)
)

cursor.execute(
    "INSERT INTO products (name, price, quantity) VALUES(?, ?, ?)",
    ("Monitor", 4500, 3)
)

cursor.execute(
    "INSERT INTO products (name, price, quantity) VALUES(?, ?, ?)",
    ("Mousepad", 500, 0)
)

cursor.execute(
    "UPDATE products SET quantity = ? WHERE name = ?",
    (15,'Mouse')
    )

cursor.execute('DELETE FROM products WHERE quantity <= 0')

cursor.execute("SELECT * FROM products")
rows = cursor.fetchall()

for row in rows:
    print(row)

print('Осталось товаров:', len(rows))

connection.commit()
connection.close()