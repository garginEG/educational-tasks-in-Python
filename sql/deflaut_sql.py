import sqlite3

connection = sqlite3.connect('tovars.Y')
cursor = connection.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS productY (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    article TEXT NOT NULL UNIQUE,
    price INTEGER NOT NULL,
    quantity INTEGER NOT NULL DEFAULT 0
    )
""")


cursor.execute(
    "INSERT INTO productY (name, article, price) VALUES (?, ?, ?)",
    ('Mouse', 'M5001', 2400)
)

cursor.execute(
    "INSERT INTO productY (name, article, price, quantity) VALUES (?, ?, ?, ?)",
    ('Monitor', 'MN001', 15700, 10)
)

cursor.execute("SELECT * FROM productY")
result = cursor.fetchall()

for finall_result in result:
    print(finall_result)

connection.commit()
connection.close()