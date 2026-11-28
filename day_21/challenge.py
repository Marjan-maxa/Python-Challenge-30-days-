# Challenge --1

# import requests

# url = "https://jsonplaceholder.typicode.com/posts"
# response = requests.get(url, timeout=10)
# response.raise_for_status()
# data = response.json()
# print(data)
# print("Total Post :", len(data))


# Challenge -- 2

# import requests
# import json

# url = "https://jsonplaceholder.typicode.com/posts"
# response = requests.get(url, timeout=10)
# data = response.json()
# filtered_data = []

# for filter in data:
#     if filter["userId"] == 2:
#         filtered_data.append(filter)


# print("Filtered Posts :", len(filtered_data))

# print("Filtered Data :", filtered_data)


# Challenge -- 3


# import requests
# import json

# url = "https://jsonplaceholder.typicode.com/posts"
# response = requests.get(url, timeout=10)
# data = response.json()
# filtered_data = []

# for filter in data:
#     if filter["userId"] == 1:
#         filtered_data.append(filter)


# print("Filtered Posts :", len(filtered_data))


# with open("user2_posts.json", "w", encoding="utf-8") as file:
#     json.dump(
#         filtered_data,
#         file,
#         indent=4,
#     )


# # challenge -- 4

with open("user2_posts.json", "r", encoding="utf-8") as file:
    saved_data = json.load(
        file,
    )

print("Total Post :", len(saved_data))


for ti in saved_data:
    print("Title :", ti["title"])


# Challenge -- 5


with open("Post_report.txt", "w", encoding="utf-8") as file:
    file.write("POST REPORT\n")
    file.write("====================\n")
    file.write(f"Total Post : {len(saved_data)}\n")

    for postt in saved_data:
        file.write(f"Id :{ postt["id"]}\n")
        file.write(f"Title : {postt["title"]}\n")


print("Report Generate Successfully !")


# mini Project


import requests
import json

url = "https://jsonplaceholder.typicode.com/posts"

try:
    # Fetch API Data
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    data = response.json()

    filtered_data = []

    print("Total Post :", len(data))

    # Filter User 3 Posts
    for post in data:
        if post["userId"] == 3:
            filtered_data.append(post)

    print("Filtered Post :", len(filtered_data))

    # Save JSON File
    with open("user3_posts.json", "w", encoding="utf-8") as file:
        json.dump(filtered_data, file, indent=4)

    # Read JSON File
    with open("user3_posts.json", "r", encoding="utf-8") as file:
        saved_data = json.load(file)

    # Write TXT File
    with open("Post_report.txt", "w", encoding="utf-8") as file:

        for post in saved_data:
            file.write(f"User ID : {post['userId']}\n")
            file.write(f"Post ID : {post['id']}\n")
            file.write(f"Title : {post['title']}\n")
            file.write(f"Body : {post['body']}\n")
            file.write("--------------------\n")

    print("Files Created Successfully!")

except requests.exceptions.Timeout:
    print("Error: API Request Timeout!")

except requests.exceptions.HTTPError as e:
    print("HTTP Error:", e)

except requests.exceptions.RequestException as e:
    print("Network Error:", e)

except json.JSONDecodeError:
    print("Error: Invalid JSON Data!")

except (OSError, PermissionError) as e:
    print("File Error:", e)

except (KeyError, TypeError) as e:
    print("Data Error:", e)

except Exception as e:
    print("Unexpected Error:", e)
