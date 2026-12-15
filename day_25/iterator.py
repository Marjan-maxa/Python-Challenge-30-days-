# number = {1, 2, 3, 4, 5}
# my_iterator = iter(number)  # as a create iterator
# print(my_iterator)  # my_iterator as a referance of iterator

# for iter in my_iterator:   # use the loop
#     print((iter))


# numbers = [10, 20, 30, 40, 50]

# my_iterator = iter(numbers)

# # First element print করো
# print(next(my_iterator))

# # Second element print করো
# print(next(my_iterator))
# # Third element print করো
# print(next(my_iterator))
# # বাকি elementগুলো for loop দিয়ে print কর


# exception handle

# while True:
#     try:

#         for item in my_iterator:
#             print(item)

#     except StopIteration:
#         break

# numbers = [10, 20, 30]

# print(iter(numbers))
# print(next(iter(numbers)))


# important concet

numbers = [10, 20, 30]

my_iterator = iter(numbers)

print(next(my_iterator))
print(next(my_iterator))

print(next(iter(numbers)))
print(next(my_iterator))

print("-------------------------------------")
### custom iterator create


class my_num:
    def __iter__(self):
        self.num = 1
        return self

    def __next__(self):
        if self.num <= 10:
            value = self.num
            self.num += 1
            return value
        else:
            raise StopIteration


number = my_num()

my_iterator = iter(number)
for num in my_iterator:
    print(num)
