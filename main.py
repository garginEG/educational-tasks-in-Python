import json



# product_name = input('Введите имя товара:')
# price = int(input('Введите цену товара:'))
# quantity = int(input('Введите кол-во товара:'))

# print ('Товар:' , product_name)
# print ('Цена:', price)
# print ('Количество:' , quantity)
# print ('Итог:' , price * quantity)

# print ('Расчет завершен')

# if quantity >= 10:
#     print ('Оптовый заказ')

# else :
#     print ('Заказ не оптовый')

# numbers = [1, 2, 3, 4, 5]
# count = 0
# total = 0

# for num in numbers:
#     if num > 5:
#         total += num
#         count += 1

# if count != 0:
#     print(total / count)

# else:
#     print('Подходящих чисел не найдено')

# scores = [4, 8, 6, 10, 3, 9]
# total_count = 0

# for score in scores:
#     if(score >= 7):
#         total_count += 1

# print (total_count)


# sales = [120, 80, 150, 60, 200]
# def count_above_target(sales , target):
#     count = 0
#     for sale_target in sales:
#         if (sale_target > target):
#             count += 1
    
#     return count

# total_count = count_above_target(sales , 100)
# print (total_count)


# def sum_above_target(sales , target):
#     count_sum_sale = 0
#     for sum_sale in sales:
#         if(sum_sale > target):
#             count_sum_sale += sum_sale

#     return count_sum_sale

# result_sale = sum_above_target(sales , 100)
# print (result_sale)

# print ('luv L >3')

# def reached_target(sales , target):
#     return sales >= target
 
# reachet_result = reached_target(1000 , 1000)
# print (reachet_result)

# price = 250
# quantity = 3
# is_member = False

# def calculate_total(price , quantity):
#     return price * quantity

# total = calculate_total(price , quantity)
# print (total)

# def gets_discount(total , is_member):
#     return total >= 1000 or is_member

# result_discount = gets_discount(total , is_member)
# print (result_discount)

# scores = [8, 6, 9, 7]

# def all_passed(scores , min_score):
#     for score in scores:
#         if score < min_score:
#             return False

#     return True

# result_score = all_passed(scores , 7)
# print (result_score)

# numbers = [3 , 5 , 8]

# def double_numberss(numbers):
#     num = []
#     for nums in numbers:
#         num.append(nums * 2)
#     return num 

# result_num = double_numberss(numbers)
# print (result_num)

# product = {
#     'name': 'Mouse',
#     'price': 1200,
#     'in_stock': True,
#     'quanty': 10
# }

# product['price'] = 1500

# print(product['name'])
# print(product['price'])
# print(product['in_stock'])
# print(product['quanty'])

# products = [
#     {"name": "Mouse", "price": 1200, "quantity": 10},
#     {"name": "Keyboard", "price": 2500, "quantity": 0},
#     {"name": "Headset", "price": 1800, "quantity": 4}
# ]

# def stock_product(products):
#     for prod in products:
#         if prod['quantity'] > 0:
#             print(prod['name'])

# stock_product(products)

# products = [
#     {"name": "Mouse", "price": 1200, "quantity": 10},
#     {"name": "Keyboard", "price": 2500, "quantity": 0},
#     {"name": "Headset", "price": 1800, "quantity": 4},
#     {"name": "Webcam", "price": 3000, "quantity": 0}
# ]

# def stock_products(products):
#     yep_stock = []
#     for prod in products:
#         if prod['quantity'] > 0:
#             yep_stock.append(prod)

#     return yep_stock

# result_stock = stock_products(products)
# print (result_stock)

# for reslt_stc in result_stock:
#     print (reslt_stc['name'])

# def calculate_stock_value(products):
#     sum_stock_product = 0
#     for prod_reslt in products:
#         if prod_reslt['quantity'] > 0:
#             sum_stock_product += prod_reslt['price'] * prod_reslt['quantity'] 
#     return sum_stock_product

# result_sum_stock = calculate_stock_value(products)
# print (result_sum_stock)

# def get_stock_summary(products):
#     stock_sclad = {
#         "available_count": 0,
#         "total_stock_value": 0
#     }
#     for stock_prod in products:
#         if stock_prod['quantity'] > 0:
#             stock_sclad["available_count"] += 1
#             stock_sclad["total_stock_value"] += stock_prod['price'] * stock_prod['quantity']

#     return stock_sclad

# result_stock_sum_scklad = get_stock_summary(products)
# print (result_stock_sum_scklad)

# product = [
#     {"name": "Mouse", "category": "Accessories"},
#     {"name": "Keyboard"},
#     {"name": "Headset", "category": "Audio"}
# ]

# for prodcts in product:
#     print(prodcts.get('name'), '—', prodcts.get('category', 'Без категории'))


# def average_available_price(products):
#     sum_count = 0
#     sum_quantity = 0

#     for stock_tovar in products:
#         if stock_tovar['quantity'] > 0:
#             sum_quantity += 1
#             sum_count += stock_tovar['price']

#     if sum_quantity > 0:
#         return sum_count / sum_quantity
            

# result_sum = average_available_price(products)
# print (result_sum)


# def list_stock(products):
#     list_ye_stock = []
#     for list_yep in products:
#         if list_yep['price'] > 1500 and list_yep['quantity'] > 0:
#             list_ye_stock.append(list_yep)
    
#     return list_ye_stock

# top_list = list_stock(products)
# print (top_list)

# for top_list_two in top_list:
#     print (top_list_two['name'])

# tasks = ["прочитать", "написать", "проверить"]

# tasks.pop(1)
# tasks.append('отправить')
# print(tasks)



# products = ["gaming-mouse", "office-keyboard", "gaming-headset"]

# for in_product in products:
#     print(in_product.strip().lower())

# for repl_product in products:
#     print(repl_product.replace( '-' , ' '))



# name = 'Gaming-Headset'

# def clean_product_name(name):
#     compl_text = name.strip().lower().replace( '-' , ' ' )
#     return compl_text

# result_txt = clean_product_name(name)
# print(result_txt)




# products = [" Mouse ", "Gaming-Headset", " KEYBOARD "]

# def clean_products(products):
#     clean_list = []
#     for cleaner in products:
#         reslt = clean_product_name(cleaner)
#         clean_list.append(reslt)

#     return clean_list

# result_clean = clean_products(products)
# print (result_clean)

# count = 0
# sum_count = 0

# while count <= 10 :
#     sum_count += count
#     count += 1
#     print (sum_count)
    
# while count <= 6:
#     if count == 4:
#         count += 1
#         continue
#     print (count)
#     count += 1


# while True:
#     try:
#         number = int(input('Введите число:'))
#         if number > 0:
#             break
#         else:
#             print('Число должно быть больше нуля')
#     except ValueError:
#         print('Это не число')

# print (number)

# products = ["Mouse", "Keyboard", "Headset", "Monitor", "Mousepad"]
# print(products[0:3])
# print(products[-2:])
# print(products[1:])
# print(products[0:3])

# prices = [1200, 2500, 1800, 4500, 500, 3200]
# sum_count = 0
# for sum_prices in prices[0:4]:
#     sum_count += sum_prices

# print (sum_count)





# задача с яндекс практикума которую я не понял
# def get_together_games(alisa_games, anfisa_games):
#     # Превращаем списки во множества и находим их пересечение
#     together_games = set(alisa_games).intersection(set(anfisa_games))
#     return together_games

# anfisa_games = [
#     'Online-chess',
#     'Города',
#     'DOOM',
#     'Крестики-нолики'
# ]
# alisa_games = [
#     'DOOM',
#     'Online-chess',
#     'Города',
#     'GTA',
#     'World of tanks'
# ]

# Вызываем функцию со списками игр в качестве параметров
# together_games = get_together_games(alisa_games, anfisa_games)
# Печатаем итоговый перечень игр в цикле
# for game in together_games:
#     print(f'👾 {game}')




# ----


# print('Hello, it's me!')
# print(Перт, -, столица, штата, Западная, Австралия)
# print('*')
# print('**')
# print('***')
# print('****')
# print('*****')
# print('******')
# print('*******')

# a = input()
# b = input()
# c = input()
# print(a)
# print(b)
# print(c)
# print('YES', sep='!', end='#')
# # print('NO', sep='#', end='!')
# delimiter = '/'
# print('a', 'b', sep=delimiter, end='+')
# print('c', 'd', sep='*', end=delimiter)
# sep1 = '#'
# end2 = '?'
# print('YES', 'NO', sep=sep1, end='+')
# print('MAYBE', 'NEVER', sep='*', end=end2)
# print('Mercury', 'Venus', sep='*', end='!')
# print('Mars', 'Jupiter', sep='**', end='?')
# print('a', 'b', 'c', sep='*')
# print('d', 'e', 'f', sep='**', end='')
# print('g', 'h', 'i', sep='+', end='%')
# print('j', 'k', 'l', sep='-', end='\n')
# print('m', 'n', 'o', sep='/', end='!')
# print('p', 'q', 'r', sep='1', end='%')
# print('s', 't', 'u', sep='&', end='\n')
# print('v', 'w', 'x', sep='%')
# print('y', 'z', sep='/', end='!')


# a = int(input())
# b = int(input())
# ab = a * a * a * a + b * b * b * b
# print(ab)


# print(numbers[3:7])
# print(numbers[::-1])


# def error_ex(numbers):
#     average = 0
#     if numbers != 0 and numbers != []:
#         average = sum(numbers) / len(numbers)
#     else:
#         return None
    
#     return average

# result = error_ex(numbers)
# print(result)

# def max_nuumbers(numbers):
#     max_num = float('-inf')
#     if numbers == []:
#         return None
#     else:
#         for num in numbers:
#             if num > max_num:
#                 max_num = num
        
    
#     return max_num

# result_max = max_nuumbers(numbers)
# print(result_max)

numbers = [1, 2, 3, 4, 5]

def sum_numbers(numbers):
    total_sum = 0
    for num in numbers:
        if num > 0:
            total_sum += num
    return total_sum

result_total_sum = sum_numbers(numbers)
print(result_total_sum)

def input_user_num():
    while True:
        try:
            user_input = int(input('Введите число: '))
            if user_input >= 1 and user_input <= 10:
                return user_input
            else:
                print('Ошибка: число должно быть от 1 до 10.')
        except ValueError:
            print('Ошибка: введите целое число.')

result_user_num = input_user_num()
print(result_user_num)

products = [
    {"name": "Mouse", "price": 1200, "quantity": 10},
    {"name": "Keyboard", "price": 2500, "quantity": 0},
    {"name": "Headset", "price": 1800, "quantity": 4},
    {"name": "Monitor", "price": 4500, "quantity": 2}
]

def calculate_stock_and_price(products):
    total_stock_products = []
    for product in products:
        if product['quantity'] > 0 and product['price'] > 1500:
            total_stock_products.append(product)
    return total_stock_products

result_calculate_stock_and_price = calculate_stock_and_price(products)
print(result_calculate_stock_and_price)

numbers = [5, 10, 15, 20, 25, 30, 35, 40]
print(numbers[1:5][::-1])