# with open("data.txt", "w") as file:   ## write operation
#     file.write("Hello Python")
with open("data.txt", "r") as file:  ##  ## read operation
    result = file.read()
print(result)


with open("data.txt", "w") as file:
    file.write("Learning Context Manager")
