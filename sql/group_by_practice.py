import sqlite3

connection = sqlite3.connect('devace.db')
cursor = connection.cursor()

# Создаём таблицу
cursor.execute("""
    CREATE TABLE IF NOT EXISTS products_grouped (
        id INTEGER PRIMARY KEY,
        name TEXT,
        category TEXT,
        price INTEGER,
        quantity INTEGER
    )
""")

# Очищаем таблицу перед новой загрузкой
cursor.execute("DELETE FROM products_grouped")

# Добавляем товары
cursor.execute(
    "INSERT INTO products_grouped (name, category, price, quantity) VALUES (?, ?, ?, ?)",
    ("Mouse", "Accessories", 1200, 10)
)

cursor.execute(
    "INSERT INTO products_grouped (name, category, price, quantity) VALUES (?, ?, ?, ?)",
    ("Mousepad", "Accessories", 500, 15)
)

cursor.execute(
    "INSERT INTO products_grouped (name, category, price, quantity) VALUES (?, ?, ?, ?)",
    ("Keyboard", "Accessories", 3000, 4)
)

cursor.execute(
    "INSERT INTO products_grouped (name, category, price, quantity) VALUES (?, ?, ?, ?)",
    ("Monitor", "Displays", 4500, 3)
)

cursor.execute(
    "INSERT INTO products_grouped (name, category, price, quantity) VALUES (?, ?, ?, ?)",
    ("TV", "Displays", 25000, 0)
)

cursor.execute(
    "INSERT INTO products_grouped (name, category, price, quantity) VALUES (?, ?, ?, ?)",
    ("Laptop", "Computers", 50000, 2)
)

cursor.execute(
    "INSERT INTO products_grouped (name, category, price, quantity) VALUES (?, ?, ?, ?)",
    ("PC", "Computers", 70000, 1)
)

# Проверяем загруженные данные
cursor.execute("SELECT * FROM products_grouped")

result = cursor.fetchall()

for row in result:
    print(row)

print('------------------')
print('------------------')
print('------------------')
print('------------------')
print('------------------')

cursor.execute("""
    SELECT
        category,
        COUNT(*) AS total_products,
        AVG(price) AS average_price,
        SUM(price * quantity) AS sum_stock_value
    FROM products_grouped
    WHERE quantity > 0
    GROUP BY category
""")
result_sort = cursor.fetchall()
for sort in result_sort:
    print(sort)



print('------------------')
print('------------------')
print('------------------')
print('------------------')
print('------------------')



cursor.execute("""
    SELECT 
        category,
        COUNT(*) AS total_count
    FROM products_grouped
    WHERE quantity > 0
    GROUP BY category
    HAVING COUNT(*) >= 2
    ORDER BY total_count DESC
""")

two_category = cursor.fetchall()    
for result_category in two_category:
    print(result_category)



print('88888888888888888888888888')




cursor.execute("""
    SELECT
        category,
        COUNT(*) AS total_products,
        AVG(price) AS average_price,
        SUM(price * quantity) AS total_stock_value
    FROM products_grouped
    WHERE quantity > 0
    GROUP BY category
    HAVING COUNT(*) >= 2
    ORDER BY total_stock_value DESC
    LIMIT 2
""")

result_finall = cursor.fetchall()
for finall in result_finall:
    print(finall)



connection.commit()
connection.close()
