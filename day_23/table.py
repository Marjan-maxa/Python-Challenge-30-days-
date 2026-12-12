import sqlite3

connection = sqlite3.connect("std_info.db")
cursor = connection.cursor()

# Create Table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS std_info (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT,
        department TEXT
    )
""")

connection.commit()

print("Table Created Successfully!")
students = [
    ("Marjan", "marjan@gmail.com", "CSE"),
    ("Rahim", "rahim@gmail.com", "EEE"),
    ("Karim", "karim@gmail.com", "CSE"),
    ("Sakib", "sakib@gmail.com", "BBA"),
    ("Nayeem", "nayeem@gmail.com", "CSE"),
    ("Hasan", "hasan@gmail.com", "EEE"),
    ("Rakib", "rakib@gmail.com", "BBA"),
]

cursor.executemany(
    "INSERT INTO std_info (name, email, department) VALUES (?, ?, ?)", students
)

connection.commit()

print("Data Inserted Successfully!")
