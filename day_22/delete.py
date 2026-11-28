import sqlite3

connection = sqlite3.connect("student.db")
cursor = connection.cursor()
cursor.execute("DELETE FROM students  WHERE id=?", (3,))
connection.commit()
connection.close
print("Deleted Successfully !")
