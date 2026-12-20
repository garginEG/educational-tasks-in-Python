import requests

url = "https://jsonplaceholder.typicode.com/unknown"

try:
    response = requests.get(url, timeout=10) 
    print(response.status_code)
    response.raise_for_status()
    prc = response.json()

    print(prc['title'])
    print(prc['body'])

except requests.exceptions.RequestException as error:
    print('Ошибка запроса',error)



