import json


# with open ('products.txt' , 'r' , encoding='utf-8') as file:
#     content = file.read()

# products = content.splitlines()

# def sort_json():
#     cleaner_list_JSON = []
#     for sotr_prod in products:
#         reslt_JSON = sotr_prod.strip()
#         cleaner_list_JSON.append(reslt_JSON)

#     return cleaner_list_JSON

# result_sort_JSON = sort_json()
# print(result_sort_JSON)

# products = ["Mouse", "Keyboard", "Headset"]

# with open("clean_products.txt", "w", encoding="utf-8") as file:
# #     file.writelines(product + "\n" for product in result_sort_JSON)



# with open ('products.json' , 'r' , encoding='utf-8') as file:
#     products = json.load(file)

# print (products)
# print (products[0]['name'])
# print (products[0]['price'])
# print (products[0]['quantity'])

# def filtr_json_object():
#     for prod_filtr in products:
#         result_filtr = [] 
#         if prod_filtr['price'] > 1500:
#             result_filtr.append(prod_filtr['name'])
#     return result_filtr

# check_result = filtr_json_object()
# print (check_result)

# for in_prod in products:
#     print (in_prod['name'], '-' ,(in_prod['price']), '-' ,(in_prod['quantity'])) 

# sum_result = 0
# for sum_price_json in products:
#     sum_result += sum_price_json['price'] * sum_price_json['quantity'] 
    
# print(sum_result)


# def in_stock_prod_json():
#     in_true_stock = []
#     for in_stock in products:
#         if in_stock['quantity'] > 0:
#             in_true_stock.append(in_stock)
#     return in_true_stock

# check_stock = in_stock_prod_json()
# print(check_result)

# with open('in_stock.json' , 'w' , encoding='utf-8') as file:
#     json.dump(in_stock_prod_json() , file , ensure_ascii=False , indent=4)

# with open ('in_stock.json' , 'r' , encoding='utf-8') as file:
#     stock_product = json.load(file)

# print(len(stock_product))
# print(stock_product[0]['name'])


with open("json/products.json", "r", encoding="utf-8") as file:
    expensev_start = json.load(file)


def results_json_expensev():
    expensev_true = []
    for expensev in expensev_start:
        if expensev['price'] >= 1800:
            expensev_true.append(expensev)
    
    return expensev_true

result_expensev = results_json_expensev()
print(result_expensev)

with open('json/expensev.json' , 'w' , encoding='utf-8') as file:
    json.dump(results_json_expensev() , file , ensure_ascii=False , indent=4)

   