import requests

url = 'https://jsonplaceholder.typicode.com/posts'

filter_posts = []


params = {
    '_limit': 20
}

try:

    response = requests.get(
        url, 
        params=params, 
        timeout=10
        )
    print(response.url)
    print(response.status_code)
    response.raise_for_status()
    posts = response.json()
    # for post in posts:
    #     if post['id'] > 15:
    #         filter_posts.append(post)
    # for post in filter_posts:
    #     print(post['id'], post['title'])
    #result = list(filter(lambda post: post['id'] > 15, posts))
    # for result_filtr in result:
    #     print(result_filtr['id'], result_filtr['title'])
    filter_post = list(filter(lambda pos: pos['userId'] == 2, posts))
    titels = list(map(lambda post: post['title'], filter_post))
    print(titels)

except requests.exceptions.RequestException as error:
    print('Ошибка запроса',error)

