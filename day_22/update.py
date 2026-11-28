import sqlite3

connection = sqlite3.connect("student.db")
cursor = connection.cursor()
cursor.execute("UPDATE students SET department =? WHERE id=?", ("CIVIL", 3))
connection.commit()
connection.close
