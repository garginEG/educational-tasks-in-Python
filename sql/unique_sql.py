import sqlite3

connection = sqlite3.connect('tovars.s')
cursor = connection.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS product (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    article TEXT NOT NULL UNIQUE,
    price INTEGER NOT NULL,
    quantity INTEGER NOT NULL
    )
""")

cursor.execute("DELETE FROM product")

cursor.execute(
    "INSERT INTO product (name, article, price, quantity) VALUES (?, ?, ?, ?)",
    ('Mouse', 'M5001', 2400, 10)
)

cursor.execute(
    "INSERT INTO product (name, article, price, quantity) VALUES (?, ?, ?, ?)",
    ('Monitor', 'MN001', 15700, 10)
)

try:
    cursor.execute(
        "INSERT INTO product (name, article, price, quantity) VALUES (?, ?, ?, ?)",
        ('Gaming_mouse', 'M5001', 2400, 10)
    )
except sqlite3.IntegrityError as error:
    print(error)

cursor.execute("SELECT * FROM product")
result = cursor.fetchall()

for finall_result in result:
    print(finall_result)

connection.commit()
connection.close()