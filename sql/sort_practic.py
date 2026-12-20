import sqlite3

connection = sqlite3.connect('devace.db')
cursor = connection.cursor()


cursor.execute("""
    CREATE TABLE IF NOT EXISTS devace (
        id INTEGER PRIMARY KEY,
        name TEXT,
        price INTEGER,
        quantity INTEGER )
""")

cursor.execute("DELETE FROM devace")

cursor.execute(
    "INSERT INTO devace (name, price, quantity) VALUES(?, ?, ?)",
    ("Mouse", 1200, 10)
)

cursor.execute(
    "INSERT INTO devace (name, price, quantity) VALUES(?, ?, ?)",
    ("Monitor", 4500, 3)
)

cursor.execute(
    "INSERT INTO devace (name, price, quantity) VALUES(?, ?, ?)",
    ("Mousepad", 500, 0)
)

cursor.execute(
    "UPDATE devace SET quantity = ? WHERE name = ?",
    (15,'Mouse')
    )

cursor.execute("""
    SELECT name, price, quantity
    FROM devace
    WHERE quantity > 0
    ORDER BY price DESC
    LIMIT 5 
""")

result_sort = cursor.fetchall()
for row in result_sort:
    print(row)

connection.commit()
connection.close()

# SELECT
#     category,
#     COUNT(*) AS total_products,
#     AVG(price) AS average_price
# FROM devace
# WHERE quantity > 0
# GROUP BY category;