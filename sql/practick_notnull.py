import sqlite3

connection = sqlite3.connect('tovars_m.db')
cursor = connection.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS products_constrains (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        price INTEGER NOT NULL,
        quantity INTEGER NOT NULL
    );
""")

cursor.execute(
    "INSERT INTO products_constrains(name, price, quantity) VALUES(?, ?, ?)",
    ('Mouse', 1200, 10)
)


try:
    cursor.execute(
        "INSERT INTO products_constrains(name, price, quantity) VALUES(?, ?, ?)",
        (None, 1200, 10)
    )
except sqlite3.IntegrityError as error:
    print(error)


cursor.execute(""" SELECT * FROM products_constrains """)
result = cursor.fetchall()
for row in result:
    print(row)

connection.commit()
connection.close()