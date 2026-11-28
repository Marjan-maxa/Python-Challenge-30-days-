import requests

url = "https://jsonplaceholder.typicode.com/posts"

params = {"userId": 1}

response = requests.get(url, params=params)

data = response.json()

for post in data:
    print(post["title"])
