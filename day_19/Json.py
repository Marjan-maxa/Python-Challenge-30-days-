 # json string to python dictonary

# import json
# data = '{"name": "Marjan", "age": 23}'
# result=json.loads(data)
# print(result)
# print([result["age"]])




# Dictionary থেকে JSON string
import json
data={
    "Employee ":"Nasir",
    "salary":"48000",
    "position":"Executive member"
}

result=json.dumps(data,indent=4)
print(result)