import json

student={
    "name":"Karim",
    "roll":"07",
    "Depty.":"Civil",
    "batch":"D-100"
    }

with open("student.json","a") as file:

    file.write(json.dumps(student,indent=4)+"\n")
    
print("json file Created !")    