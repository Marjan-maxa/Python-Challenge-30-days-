# Challenges -- 1

import threading
import time


def task():
    print("Task Started !")
    time.sleep(2)
    print("Task Completed")


thread = threading.Thread(target=task)
thread.start()
print("Main Task Started !")


# Challenges --2

import threading
import time


def download_file():
    print("Started Download File")
    time.sleep(2)
    print("Download Completed !")


def fetch_file():
    print("Started Fetch File")
    time.sleep(2)
    print("Completed Fetch File!")


def read_file():
    print("Started Read File")
    time.sleep(2)
    print("Completed Read File!")


thread1 = threading.Thread(target=download_file)
thread2 = threading.Thread(target=fetch_file)
thread3 = threading.Thread(target=read_file)


thread1.start()
thread2.start()
thread3.start()


thread1.join()
thread2.join()
thread3.join()

print("Task Completed !")


# Challenges-- 3


import threading
import time


def calculate_square(number):
    result = number**2
    print(f"Square of {number} ={result}")


thread1 = threading.Thread(target=calculate_square, args=(1,))
thread2 = threading.Thread(target=calculate_square, args=(2,))
thread3 = threading.Thread(target=calculate_square, args=(3,))
thread4 = threading.Thread(target=calculate_square, args=(4,))
thread5 = threading.Thread(target=calculate_square, args=(5,))


thread1.start()
thread2.start()
thread3.start()
thread4.start()
thread5.start()


thread1.join()
thread2.join()
thread3.join()
thread4.join()
thread5.join()

print("All Tasks Completed !")


# Challenge -- 4

import threading

counter = 0
lock = threading.Lock()


def increase():
    global counter
    for _ in range(50000):
        with lock:
            counter += 1


t1 = threading.Thread(target=increase)
t2 = threading.Thread(target=increase)
t1.start()
t2.start()
t1.join()
t2.join()
print("Counter :", counter)


# Challenges -- 5

from concurrent.futures import ThreadPoolExecutor
import time


def square(number):
    result = number**2
    print(f"Sqare of {number} ={result}")
    time.sleep(2)
    return result


with ThreadPoolExecutor(max_workers=3) as executor:
    results = executor.map(square, [1, 2, 3, 4, 5])
    for re in results:
        print(re)

print("All Tasks Finished !")


###  mini project

import threading
import time


def task_one():
    print("Task One Started!")
    for i in range(1, 6):
        print(f"Numbers :{i}")
    time.sleep(1)


print("Task One Completed!")


def task_two():
    print("Task Two Started!")
    for i in range(1, 6):
        print(f"Square of {i}={i**2}")
    time.sleep(1)
    print("Task Two Comleted !")


def task_three():
    print("Task Three Started!")
    for i in range(1, 6):
        print(f"qube of {i}={i**3}")
    time.sleep(1)
    print("Task Three are Comleted!")


t1 = threading.Thread(target=task_one)
t2 = threading.Thread(target=task_two)
t3 = threading.Thread(target=task_three)


t1.start()
t2.start()
t3.start()


t1.join()
t2.join()
t3.join()

print("Automation Completed!")
