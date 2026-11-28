import requests
import json

url = "https://jsonplaceholder.typicode.com/posts"
response = requests.get(url, timeout=10)
data = response.json()
filtered_data = []

for filter in data:
    if filter["userId"] == 1:
        filtered_data.append(filter)


print("Filtered Posts :", len(filtered_data))


with open("filtered_posts.json", "w", encoding="utf-8") as file:
    json.dump(filtered_data, file, indent=5)

print("Json file Created !")


###--------------------------------############


with open("filtered_posts.json", "r", encoding="utf-8") as file:
    saved_data = json.load(file)

print("Total saved Posts :", len(saved_data))


for post in saved_data:

    print("User Id :", post["userId"])
    print("Id :", post["id"])
    print("Title :", post["title"])


# Automatic Report Generation


with open("Post_report.txt", "w", encoding="utf-8") as file:
    file.write("POST REPORT\n")
    file.write("====================\n")
    file.write(f"Total Post : {len(saved_data)}\n")

    for postt in saved_data:
        file.write(f"Id :{ postt["id"]}\n")
        file.write(f"Title : {postt["title"]}\n")


print("Report Generate Successfully !")
