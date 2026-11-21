import requests
url="https://jsonplaceholder.typicode.com/posts"
try:
    response=requests.get(url,timeout=10)
    response.raise_for_status()
    data=response.json()
    for info in data[:4]:
        print("User Id :",info["userId"])
        print("Id :",info["id"])
        print("Title :",info["title"])
        print("Body :",info["body"])
    

except requests.exceptions.ConnectionError as e:
    print("Api Error :",e)
except ValueError :
    print("Invalid Json Data !")        