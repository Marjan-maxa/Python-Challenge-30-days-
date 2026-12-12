import sqlite3

connection = sqlite3.connect("std_info.db")
cursor = connection.cursor()

# WHERE
# cursor.execute("SELECT * FROM std_info WHERE department= ?", ("CSE",))
# data = cursor.fetchall()
# print("CSE Students :")
# for student in data:
#     print(student)


# # ORDER BY
# cursor.execute("SELECT * FROM std_info ORDER BY name ASC")
# data = cursor.fetchall()
# print("Student by name :")
# for student in data:
#     print(student)

# # 3. LIMIT

# cursor.execute("SELECT * FROM std_info ORDER BY id DESC LIMIT 3")
# data = cursor.fetchall()
# print("------------------------------------")
# print("Latest Students :")
# for student in data:
#     print(student)


# # COUNT

# cursor.execute("SELECT COUNT(*) FROM std_info")
# data = cursor.fetchone()
# print("Total Student :", data[0])


# # GROUP BY
# cursor.execute("""SELECT COUNT(*) FROM std_info GROUP BY department """)
# data = cursor.fetchall()
# print("-----------------------------------")
# print("Department wise Student :")
# for dpt in data:
#     print(dpt)
# connection.close()


# Challenge - 2


# 1--
cursor.execute("SELECT * FROM std_info")
data = cursor.fetchall()
print(" All Students :")
for student in data:
    print(student)


# 2
cursor.execute("SELECT * FROM std_info WHERE department= ?", ("CSE",))
data = cursor.fetchall()
print("CSE Students :")
for student in data:
    print(student)


# 3

cursor.execute("SELECT COUNT(DISTINCT department) FROM std_info")

total_department = cursor.fetchone()

print("Total Unique Departments:", total_department[0])


# 4


cursor.execute("""
    SELECT department, COUNT(*)
    FROM std_info
    GROUP BY department
    """)

data = cursor.fetchall()

for department in data:
    print(department)


# 5

cursor.execute("""
    SELECT department, COUNT(*) AS total_students
    FROM std_info
    GROUP BY department
    ORDER BY total_students DESC
    LIMIT 1
    """)

data = cursor.fetchone()
print("Department with most Student :", data[0])
print("Total Students :", data[1])


# Challenge - 5

cursor.execute("""
    SELECT department, COUNT(*) AS total_students
    FROM std_info
    GROUP BY department
    HAVING COUNT(*) > 1
    """)

data = cursor.fetchall()

for department in data:
    print(department)
