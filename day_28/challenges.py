# Challenge -- 1

import multiprocessing
import time


def task():
    print("Process Started !")
    time.sleep(2)
    print("Process Completed!")


if __name__ == "__main__":
    process = multiprocessing.Process(target=task)
    process.start()
    process.join()

print("All Task Completed !")


# Challenge -- 2

import multiprocessing


def print_number():
    for i in range(1, 6):
        print("Numbers :", i)


def print_square():
    for i in range(1, 6):
        print("Square :", i**2)


def print_cube():
    for i in range(1, 6):
        print("Cube :", i**3)


if __name__ == "__main__":
    p1 = multiprocessing.Process(target=print_number)
    p2 = multiprocessing.Process(target=print_square)
    p3 = multiprocessing.Process(target=print_cube)

    p1.start()
    p2.start()
    p3.start()

    p1.join()
    p2.join()
    p3.join()


print("All Processes Completed!")


# Challenge -- 3

import multiprocessing


import time


def factorial(number):

    return 1 if number == 0 else number * factorial(number - 1)


if __name__ == "__main__":

    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    with multiprocessing.Pool(processes=3) as pool:
        result = pool.map(factorial, numbers)
    print(result)


# Challenge -- 4

import multiprocessing


def send_message(queue):
    for i in range(1, 6):
        queue.put(i)


if __name__ == "__main__":
    queue = multiprocessing.Queue()
    process = multiprocessing.Process(target=send_message, args=(queue,))
    process.start()
    process.join()
    total = 0
    for i in range(1, 6):
        message = queue.get()
        print("Receiver :", message)
        total += message
    print("Total :", total)


# Challenge -- 5


import multiprocessing


def increase(counter):
    for i in range(10000):
        with counter.get_lock():
            counter.value += 1


if __name__ == "__main__":
    counter = multiprocessing.Value("i", 0)
    p1 = multiprocessing.Process(target=increase, args=(counter,))

    p2 = multiprocessing.Process(target=increase, args=(counter,))
    p1.start()
    p2.start()

    p1.join()
    p2.join()

    print(counter.value)


## mini Project


from concurrent.futures import ProcessPoolExecutor

numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]


def cal_square(number):
    return number**2


def cal_cube(number):
    return number**3


if __name__ == "__main__":
    with ProcessPoolExecutor(max_workers=3) as executor:
        squares = list(executor.map(cal_square, numbers))
        cube = list(executor.map(cal_cube, numbers))

    print("Square Results :", squares)
    print("Cube Result :", cube)

    print("Total Square :", sum(squares))
    print("Total Cube :", sum(cube))
