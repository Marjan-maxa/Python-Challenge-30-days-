import requests

url = "https://jsonplaceholder.typicode.com/posts"

student = {
    "title": "Learning Python",
    "body": "Today I am learning API and JSON",
    "userId": 1
}

response = requests.post(url, json=student)

print("Status:", response.status_code)
print("Response:", response.json())