import requests
student={
    "name":"Md. Baktear Udden Marjan",
    "Roll":"05",
    "Dept.":"CSE",
    "Batch":"93",
    "cgpa":"3.73",
    "Institute":"Dhaka International University"
    }

url="https://jsonplaceholder.typicode.com/posts"
response=requests.post(url,json=student)
print("Status Code :",response.status_code)
print("Response :",response.json())