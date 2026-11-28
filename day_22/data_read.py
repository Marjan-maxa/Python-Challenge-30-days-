import sqlite3

connection = sqlite3.connect("student.db")
cursor = connection.cursor()
cursor.execute("SELECT * FROM  students")
data = cursor.fetchall()
for student in data:
    print("ID:", student[0])
    print("Name:", student[1])
    print("Email:", student[2])
    print("Department:", student[3])
    print("--------------------")
connection.close


# fetch one data

import sqlite3

connection = sqlite3.connect("student.db")
cursor = connection.cursor()
std_id = 3
cursor.execute("SELECT * FROM  students WHERE id=?", (std_id,))
data = cursor.fetchone()
print(data)
connection.close
