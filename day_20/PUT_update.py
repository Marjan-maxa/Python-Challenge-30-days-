import  requests

updated_data = {
    "id": 1,
    "title": "Learning Python Advanced",
    "body": "Today I am learning API CRUD",
    "userId": 1
}

url="https://jsonplaceholder.typicode.com/posts/1"
response=requests.put(url,json=updated_data)
print("Status Code :",response.status_code)
print("Response :",response.json())