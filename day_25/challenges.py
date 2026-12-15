# Challenge -- 1
numbers = [5, 10, 15, 20, 25]
my_iterator = iter(numbers)
while True:
    try:

        num = next(my_iterator)
        print(num)
    except StopIteration:
        break


# # Chalenge -- 2


# class my_num:
#     def __iter__(self):
#         self.num = 1
#         return self

#     def __next__(self):
#         if self.num <= 10:
#             value = self.num
#             self.num += 1
#             return value
#         else:
#             raise StopIteration


# numbers = my_num()

# my_iterator = iter(numbers)
# for nums in my_iterator:
#     print(nums)


# # Challenge -- 3


# def generator():

#     for num in range(1, 21):
#         if num % 2 == 0:
#             yield num


# for i in generator():
#     print(i)


# # Challenges -- 4

# cube = (num**3 for num in range(1, 101))

# for i in range(10):
#     print(next(cube))


# ### mini project


# def generator(start, end):
#     for number in range(start, end + 1):
#         if number % 2 == 0:
#             yield number


# total = 0

# for num in generator(1, 10):
#     square = num**2
#     print(f"{num}² ={square}")
#     total += square

# print("Total :", total)
