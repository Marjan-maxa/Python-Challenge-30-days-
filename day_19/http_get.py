import requests
url="https://jsonplaceholder.typicode.com/users/1"
try:
    response=requests.get(url,timeout=10)
    response.raise_for_status()
    print("Status Code : ",response.status_code)
    data=response.json()
    print("Succressfully data get :")


    print(data["address"]["city"])
    print(data["address"]["zipcode"])
    print(data["phone"])
except requests.exceptions.RequestException as e:
    print("API Error :",e)
except ValueError :
    print("Invalid Exception !")    