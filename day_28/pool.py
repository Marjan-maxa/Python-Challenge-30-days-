import multiprocessing
import time


def factorial(number):
    return 1 if number == 0 else number * factorial(number - 1)


if __name__ == "__main__":
    numbers = [1, 2, 3, 4, 5]
    with multiprocessing.Pool(processes=5) as pool:
        results = pool.map(square, numbers)
    print(results)
