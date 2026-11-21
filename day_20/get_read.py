import requests
url="https://jsonplaceholder.typicode.com/posts"
response=requests.get(url)
response.raise_for_status()
data=response.json()
for info in data[:5]:
    print("User Id:",info["userId"])
    print("Id :",info["id"])
    print("Title :",info["title"])
    print("Body :",info["body"])