# class My_class:
#     def __enter__(self):
#         print("Entering Context")
#         return self

#     def __exit__(self, exc_type, exc, tb):
#         print("Existing Content")


# with My_class() as obj:
#     print("Inside context")


# class My_context:
#     def __enter__(self):
#         print("Starting..")
#         return self

#     def __exit__(self, exc_type, exc, tb):
#         print("Cleaning UP")
#         if exc_type:
#             print("Exception :", exc)
#         return False


# with My_context():
#     print("Working")
#     raise ValueError("Something Went Worng!")


###  Practical Custom Context Manager


# class FileManager:
#     def __init__(self, fileName, mode):
#         self.filename = fileName
#         self.mode = mode

#     def __enter__(self):
#         print("Opening File..")
#         self.file = open(self.filename, self.mode)
#         return self.file

#     def __exit__(self, exc_type, exc, tb):
#         print("Closing File...")
#         self.file.close()
#         return False


# with FileManager("data.txt", "w") as file:
#     file.write("Learning ML ")


####### uding contextlib

# from contextlib import contextmanager


# @contextmanager
# def context_manager():
#     print("Starting Context ")

#     try:
#         yield
#     finally:
#         print("cleaning up")


# with context_manager():
#     print("Inside Context")


#### using in database

import sqlite3

connection = sqlite3.connect("student_in.db")

try:
    with connection:

        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS test (
                id INTEGER PRIMARY KEY,
                name TEXT
            )
        """)

finally:
    connection.close()
