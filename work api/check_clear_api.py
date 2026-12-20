import json

posts = [
    {"id": 1, "title": "Python"},
    {"id": 2, "title": None},
    {"id": 3},
    {"id": 4, "title": ""},
    {"id": 5, "title": 123},
    {"id": 6, "title": "Data Engineering"}
]

valid_post = []
invalid_post = []

def validate_post(post):
    
    post_id = post.get('id')
    title = post.get('title')
    
    return (
        
        post_id is not None
        and isinstance(post_id, int)
        and post_id > 0
        and title is not None 
        and isinstance(title, str)
        and bool(title.strip())
    )

for post in posts:
    result = validate_post(post)
    if result == True:
        valid_post.append(post)
    else:
        invalid_post.append(post)



print(valid_post)
print('Количество записей:',len(valid_post))
print(invalid_post)
print('Количество записей:',len(invalid_post))


titles = [
    None,
    123,
    "",
    "Data Engineering"
]

def validate_title(titles):

    if titles is None:
        return 'Заголовок отсутствует'

    if not isinstance(titles, str):
        return 'Неправильный тип'

    if not titles.strip():
        return 'Заголовок пустой'
        
    return None



for check_err_post in posts:   
    title = check_err_post.get('title')
    error = validate_title(title)
    print(error)



valid_post = []
invalid_post = []
for postt in posts:
    error = validate_title(postt.get('title'))
    if error is None:
        valid_post.append(postt)
    else:
        invalid_post.append({
            'post': postt,
            'error' : error})
print(f'valid post{valid_post}')
print(f'invalid post{invalid_post}')

print('555555555555555555555555555555555555555555')
error_counts = {}
for invalid in invalid_post:
    reason = invalid['error']
    if reason in error_counts:
        error_counts[reason] += 1
    else:
        error_counts[reason] = 1

print(error_counts)

with open('output/valid_post.json' , 'w' , encoding='utf-8') as file:
    json.dump(valid_post, file, ensure_ascii=False, indent=4)

with open('output/invalid_post.json' , 'w' , encoding='utf-8') as file:
    json.dump(invalid_post, file, ensure_ascii=False, indent=4)

with open('output/error_report.json' , 'w' , encoding='utf-8') as file:
    json.dump(error_counts, file, ensure_ascii=False, indent=4)

def run_quality_pipeline(post):
    valid = []
    invalid = []
    error_count = {}

    for posts in post:
        error = validate_title(posts.get('title'))
        if error is None:
            valid.append(posts)
        else:
            invalid.append({
                'post': posts,
                'error' : error})

    for invl in invalid:
        res = invl['error']
        if res in error_count:
            error_count[res] += 1
        else:
            error_count[res] = 1


    return {
        'valid': valid,
        'invalid': invalid, 
        'report': error_count
        }

result = run_quality_pipeline(posts)
print(result["valid"])
print(result["invalid"])
print(result["report"])


with open('output/valid_post.json' , 'r' , encoding='utf-8') as file:
    valid_output = json.load(file)

with open('output/invalid_post.json' , 'r' , encoding='utf-8') as file:
    invalid_output = json.load(file)

with open('output/error_report.json' , 'r' , encoding='utf-8') as file:
    error_output = json.load(file)


total = len(valid_output) + len(invalid_output)
valid_cnt = len(valid_output)
invalid_cnt = len(invalid_output)

print("=== Data Quality Report ===")
print(f"Всего записей: {total}")
print(f"Валидных:      {valid_cnt}")
print(f"Отклонено:     {invalid_cnt}")
print()
print("Причины:")
for reason, cnt in error_output.items():
    print(f"  - {reason}: {cnt}")