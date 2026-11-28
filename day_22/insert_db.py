import sqlite3

connection = sqlite3.connect("student.db")
cursor = connection.cursor()
name = "Abdullah"
email = "abdullah12@gmail.com"
department = "EEE"
cursor.execute(
    "INSERT INTO  students(name,email,department) VALUES(?,?,?)",  # save the SQL injection attack
    (name, email, department),
)
connection.commit()
connection.close()
print("Data Added Successfully !")
