import sqlite3

connection = sqlite3.connect("student.db")
Cursor = connection.cursor()
print("Cursor Created !")
