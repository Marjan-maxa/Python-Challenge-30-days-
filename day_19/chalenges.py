# challenge --1

import json
data='{"name": "Marjan","age": 22,"language": "Python"}'
result=json.loads(data)
print(result)
print(result['name'])
print(result['language'])





#challenge -- 2

import json


with open("employee.json","r") as file:
    data=json.load(file)
    
print(data)    

















# chalenge -- 3

import requests
url="https://jsonplaceholder.typicode.com/users/1"
response=requests.get(url, timeout=10)
response.raise_for_status()
data=response.json()
print(data["name"])
print(data["username"])
print(data["address"]["city"])













# challenges --4



import requests
url="https://jsonplaceholder.typicode.com/posts"
response=requests.get(url, timeout=10)
data=response.json()
for post in data[:5]:
    print(post["title"])




















# challenge -- 5


import requests

url="https://jsonplaceholder.typicode.com/posts"

try :
    response=requests.get(url, timeout=10)
    data=response.json()
    for post in data[:5]:
        print(post["title"])
        
except requests.exceptions.ConnectionError as e:
    print("HTTP Request Error", e)        
except ValueError:
    print("System Crashed !")











# mini Project


import requests
import json
url="https://jsonplaceholder.typicode.com/users"

try :
    response=requests.get(url, timeout=10)
    response.raise_for_status()
    users=response.json()
    print("========== USER INFORMATION ==========")
    for data in users :
        print("Name :",data["name"])
        print("User-Name :",data["username"])
        print("Email :",data["email"])
        print("Phone :",data["phone"])
        print("City :",data["address"]["city"])
     
    with open("users.json", "w") as file:
        file.write(json.dumps(data,indent=4))
    
    print("======================================")    
    print("json file Created Suessfully !")    
        
except requests.exceptions.ConnectionError as e:
    print("HTTP Request Error", e)        
except ValueError:
    print("System Crashed !")



























 



