import json
import csv

# with open('json/csv/products.csv' , 'r' , encoding='utf-8') as file:
#     reader = csv.DictReader(file)
    


# def calculate_csv():
#     big_count = 0
#     sum_count = 0
#     for row in reader:
#         if int(row['price']) > 1000:
#                 big_count += 1
#                 sum_count += int(row['price'])
#     print(big_count)
#     print(sum_count)
#     return big_count , sum_count

# result_calculate = calculate_csv()
# print(result_calculate)

# def stock_product_csv():
# #    sum_all_stock_product = 0
#     sum_quantity_stock = 0
#     for stock in reader:
#          if int(stock['quantity']) > 0:
#               sum_quantity_stock += int(stock['price']) * int(stock['quantity'])
#     return sum_quantity_stock

# result_stock_quantity = stock_product_csv()
# print(result_stock_quantity)

products = [
    {"name": "Mouse", "price": 1200, "quantity": 10},
    {"name": "Keyboard", "price": 2500, "quantity": 0},
    {"name": "Headset", "price": 1800, "quantity": 4}
]

with open('json/csv/products_out.csv' , 'w' , encoding='utf-8' , newline='') as file:
    writer = csv.DictWriter(file, fieldnames=['name' , 'price' , 'quantity'])
    writer.writeheader()
    writer.writerows(products)

# def stock_quantity():
#     for product in products:
#         if product['quantity'] > 0:
#             with open('json/csv/in_stock_out.csv' , 'w' , encoding='utf-8' , newline='') as file:
#                 stock = csv.DictWriter(file , fieldnames=['name' , 'price' , 'quantity'])
#                 stock.writeheader()
#                 stock.writerows(product)

# stock_quantity()
stock_product = []
def stock_quantity(products):
    for product in products:
        if product['quantity'] > 0:
            stock_product.append(product)
    return stock_product

result_check_stock = stock_quantity(products)
print(result_check_stock)

with open('json/csv/in_stock_out.csv' , 'w' , encoding='utf-8' , newline='') as file:
    stock = csv.DictWriter(file, fieldnames=['name', 'price', 'quantity'])
    stock.writeheader()
    stock.writerows(stock_product)

print('--------------------------------------')

result = []
with open('json/csv/products.csv' , 'r' , encoding='utf-8') as file:
    check_str = csv.DictReader(file)
    for row in check_str:
        if int(row['quantity']) > 0:
            row['total'] = int(row['price']) * int(row['quantity'])
            result.append(row)
    print(result)

with open('json/csv/stock_report.json' , 'w' , encoding='utf-8') as file:
    json.dump(result , file , ensure_ascii=False , indent=4)