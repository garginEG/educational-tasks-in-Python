import sqlite3

connection = sqlite3.connect('relationships.db')
cursor = connection.cursor()

cursor.execute("PRAGMA foreign_keys = ON")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS customers (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    product TEXT NOT NULL,

    FOREIGN KEY (customer_id)
    REFERENCES customers(id)
    )
""")


cursor.execute("DELETE FROM orders")
cursor.execute("DELETE FROM customers")


customers = [
    ('Egor',),
    ('Alex',),
    ('Viktor',),
    ('Nikita',)
]

cursor.executemany(
    "INSERT INTO customers (name) VALUES (?)",
    customers
)

cursor.execute(
    "INSERT INTO orders (customer_id, product) VALUES (?, ?)",
    (1, "Laptop")
)

cursor.execute(
    "INSERT INTO orders (customer_id, product) VALUES (?, ?)",
    (1, "Mouse")
)

cursor.execute(
    "INSERT INTO orders (customer_id, product) VALUES (?, ?)",
    (2, "Monitor")
)

cursor.execute(
    "INSERT INTO orders (customer_id, product) VALUES (?, ?)",
    (2, "Keyboard")
)

cursor.execute(
    "INSERT INTO orders (customer_id, product) VALUES (?, ?)",
    (3, "Mousepad")
)

connection.commit()

cursor.execute("SELECT * FROM customers")
result = cursor.fetchall()

for row in result:
    print(row)

cursor.execute("SELECT * FROM orders")
result_order = cursor.fetchall()

for rows in result_order:
    print(rows)

cursor.execute("""
    SELECT
        customers.name,
        orders.product
    FROM customers
    INNER JOIN orders
    ON customers.id= orders.customer_id
""")
fetch = cursor.fetchall()
for result_fetch in fetch:
    print(result_fetch)

cursor.execute("""
    SELECT customers.name
    FROM customers
    LEFT JOIN orders
    ON customers.id = orders.customer_id
    WHERE orders.id IS NULL
""")
nullOrder = cursor.fetchall()
for not_order in nullOrder:
    print(not_order)


connection.close()