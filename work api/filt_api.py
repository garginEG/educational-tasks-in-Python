import requests

posts = [
    {
        "userId": 2,
        "id": 11,
        "title": "Working with Python",
        "body": "Learn Python every day"
    },
    {
        "userId": 2,
        "id": 12,
        "title": "SQL basics",
        "body": "Learn SQL and databases"
    },
    {
        "userId": 1,
        "id": 13,
        "title": "Data Engineering",
        "body": "Working with data pipelines"
    }
]

def transform_post(posts):
    trans_post = {
        'post_id': posts['id'],
        'title': posts['title'],
        'title_length': len(posts['title'])
    }

    return trans_post

ok_publick = filter(lambda post: post['userId'] == 2, posts)
prepared_posts = list(map(transform_post, ok_publick))
print(prepared_posts)