# def get_numbers():
#     yield 10
#     yield 20
#     yield 30


# for num in get_numbers():
#     print(num)


numbers = (x * x for x in range(4))
for nums in numbers:
    print(nums)

for i in range(10):
    print(next(numbers))
