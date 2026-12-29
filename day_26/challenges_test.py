## Challenges -- 1

with open("my_info.txt", "w") as file:
    file.write("My name is Marjan.Now I learn Advanced Python")
print("File Closed :", file.closed)


# ## Challenges -- 2


# class My_Context:

#     def __enter__(self):
#         print("Starting Context ...")
#         return self

#     def __exit__(self, exc_type, exc, tb):
#         print("Ending Context...")


# with My_Context():
#     print("Iner Context")


# #### Challenges -- 3


# class My_Class:
#     def __enter__(self):
#         print("Starting Content")

#     def __exit__(self, exc_type, exc_val, tb):
#         print("Clening Up!")
#         if exc_type:
#             print("Exception :", exc_val)
#         return False


# with My_Class():
#     print("Inner Class")
#     raise ValueError("Something Went Worng!")


# ### Challenges -- 4

# from contextlib import contextmanager


# @contextmanager
# def Context_Manager():
#     print("Starting...")
#     try:
#         yield
#     finally:
#         print("Cleaning Up!")


# with Context_Manager():
#     print("Inner Context")


# ###### mini project


# class FileManager:
#     def __init__(self, filename, mode):
#         self.filename = filename
#         self.mode = mode

#     def __enter__(self):
#         print("Opening File!")
#         self.file = open(self.filename, self.mode)
#         return self.file

#     def __exit__(self, exc_type, exc, tb):
#         print("Closing File!")
#         self.file.close()
#         print("File Closed:", self.file.closed)
#         return False


# with FileManager("my_info.txt", "w") as file:
#     file.write("Hi, Sorno! hOW are you?")
