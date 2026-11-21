# Challenge -- 1


import requests

Post = {
    "title": "Learning Python CRUD",
    "body": "Today I am learning POST request",
    "userId": 1,
}
url = "https://jsonplaceholder.typicode.com/posts"

response = requests.post(url, json=Post)

print(response.status_code)
print(response.json())


# Challenge -- 2
import requests

url = "https://jsonplaceholder.typicode.com/posts"
response = requests.get(url, timeout=10)
response.raise_for_status()
data = response.json()

for info in data[:11]:
    print("UserId :", info["userId"])
    print("Title :", info["title"])
    print("ID :", info["id"])


# Challenge -- 3

import requests

updated_data = {
    "id": 1,
    "title": "Learning Python Advanced",
    "body": "Today I am learning API CRUD",
    "userId": 1,
}

url = "https://jsonplaceholder.typicode.com/posts/1"
response = requests.put(url, json=updated_data)
print("Status Code :", response.status_code)
print("Response :", response.json())


# Challenge -- 4


import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

updated_data = {"title": "Python Advanced"}

response = requests.patch(url, json=updated_data)

print(response.status_code)
print(response.json())


# # Challenge -- 5


import requests

url = "https://jsonplaceholder.typicode.com/posts/5"
response = requests.delete(url)
print("Status Code :", response.status_code)
print("Post Deleted Successfully !")


# mini project


import requests

url = "https://jsonplaceholder.typicode.com/users"
try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    data = response.json()
    print("Fetched Data :", data)
    print("---------------------------------------")
    for info in data[:5]:
        print("Name :", info["name"])
        print("E-mail :", info["email"])
        print("City :", info["address"]["city"])

    new_data = {
        "id": 5,
        "name": "Md. Marjan",
        "username": "Bret",
        "email": "Sincere@april.biz",
        "address": {
            "street": "Kulas Light",
            "suite": "Apt. 556",
            "city": "Gwenborough",
            "zipcode": "92998-3874",
            "geo": {"lat": "-37.3159", "lng": "81.1496"},
        },
    }
    POST_RES = requests.post(url, json=new_data)
    print("Data is Updated !")

    updated_data = {
        "name": "Marjan",
        "email": "marjan@example.com",
        "username": "marjan123",
    }
    put_res = requests.put(url, json=updated_data)
    print("Status Code :", put_res.status_code)
    print("Response :", put_res.json())

    delete_url = "https://jsonplaceholder.typicode.com/users/1"
    del_res = requests.delete(delete_url)
    print(del_res.status_code)
    print("One User deleted Successfuly !")

except requests.exceptions.ConnectionError as e:
    print("API Error :", e)
except ValueError:
    print("System Crushed !")
