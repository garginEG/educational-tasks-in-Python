import sqlite3

connection = sqlite3.connect('warehouse.db')
cursor = connection.cursor()

# достаем элемент
cursor.execute("SELECT * FROM products")
rows = cursor.fetchall()

for row in rows:
    print(row)

cursor.execute(
    "INSERT INTO products (name, price, quantity, sum_price) VALUES (?, ?, ?, ?)" ,
    ("USB-C Hub", 1900, 7, 13300)
)

cursor.execute(
    "UPDATE products SET quantity = ? WHERE name = ?" ,
    (12, 'Mouse')
)

cursor.execute(
    "DELETE FROM products WHERE name = ?",
    ('Keyboard',)
)

cursor.execute("""
    INSERT INTO products (name, price, quantity, sum_price)
    VALUES ('Keyboard', 3500, 10, 35000)
""")

connection.commit()

cursor.execute('SELECT * FROM products WHERE quantity > 0 and price > 1000')
tovar = cursor.fetchall()

for tovars in tovar:
    print(tovars)

connection.close()