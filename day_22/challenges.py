# Chhallenge -- 1
import sqlite3

connection = sqlite3.connect("student.db")
cursor = connection.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
                   id INTEGER PRIMARY KEY,
                   name TEXT,
                   email TEXT,
                   department TEXT
               )
               """)
connection.close()
print("Table Created !")


# Challenge -- 2

import sqlite3

connection = sqlite3.connect("student.db")
cursor = connection.cursor()
students_li = [
    ("Marjan", "marjan@gmail.com", "CSE"),
    ("Rahim", "rahim@gmail.com", "SWE"),
    ("Karim", "karim@gmail.com", "IT"),
]
cursor.execute(
    "INSERT INTO  students(name,email,department) VALUES(?,?,?)",  # save the SQL injection attack
    students_li,
)
connection.commit()
connection.close()
print("Data Added Successfully !")


# Challenge -- 3

import sqlite3

connection = sqlite3.connect("student.db")
cursor = connection.cursor()
cursor.execute("SELECT * FROM students")
data = cursor.fetchall()
for student in data:
    print("Id :", student[0])
    print("Name :", student[1])
    print("e-mail :", student[2])
    print("Department :", student[3])

connection.commit()
connection.close()
print("Data View Successfully !")


# Challenge -- 4
import sqlite3

connection = sqlite3.connect("student.db")
cursor = connection.cursor()
cursor.execute("UPDATE students SET department= ? WHERE id=?", ("SWE", 1))
connection.commit()
connection.close()
print("Updated Successfully !")


# Chalenge -- 5

import sqlite3

connection = sqlite3.connect("student.db")
cursor = connection.cursor()
cursor.execute("DELETE FROM students  WHERE id=?", (3,))
connection.commit()
connection.close
print("Deleted Successfully !")


# Mini Project

import sqlite3

try:
    connection = sqlite3.connect("student.db")
    cursor = connection.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students(
                       id INTEGER PRIMARY KEY,
                       name TEXT,
                       email TEXT,
                       department TEXT
                   )
                   """)

    students_li = [
        ("Marjan", "marjan@gmail.com", "CSE"),
        ("Rahim", "rahim@gmail.com", "SWE"),
        ("Karim", "karim@gmail.com", "IT"),
    ]

    cursor.executemany(
        "INSERT INTO students(name,email,department) VALUES(?,?,?)", students_li
    )

    cursor.execute("SELECT * FROM students")
    data = cursor.fetchall()
    print("All Students :", data)

    student_id = int(input("Enter Student ID: "))
    cursor.execute("SELECT * FROM students WHERE id = ?", (student_id,))
    student = cursor.fetchone()
    print("Selected Student:", student)

    cursor.execute("UPDATE students SET department=? WHERE id=?", ("SWE", 2))
    cursor.execute("DELETE FROM students WHERE id=?", (1,))

    connection.commit()
    connection.close()
    print("Successfully Implemented !!")

except sqlite3.Error as error:
    print("Database error:", error)
