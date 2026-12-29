# import threading
# import time


# def task():
#     print("Task Started!")
#     time.sleep(2)
#     print("Task Completed!")


# thread = threading.Thread(target=task)
# thread.start()
# print("Main Thread Running!")


# import threading
# import time


# def download_file(file_name):
#     print(f"Downloding {file_name}")
#     time.sleep(2)


# t1 = threading.Thread(
#     target=download_file,
#     args=("file1.pdf",),
# )
# t2 = threading.Thread(
#     target=download_file,
#     args=("file2.pdf",),
# )
# t3 = threading.Thread(
#     target=download_file,
#     args=("file3.pdf",),
# )
# t1.start()
# t2.start()
# t3.start()

# t1.join()
# t2.join()
# t3.join()

# print("All DFownload Completed !")


# import threading

# counter = 0
# lock = threading.Lock()


# def increase():
#     global counter

#     for _ in range(100000):
#         with lock:

#             counter += 1


# t1 = threading.Thread(target=increase)
# t2 = threading.Thread(target=increase)

# t1.start()
# t2.start()

# t1.join()
# t2.join()

# print("Counter:", counter)


# threadpool Executor

from concurrent.futures import ThreadPoolExecutor
import time


def task(number):
    print(f"Task {number} started")
    time.sleep(2)
    return f"Task {number} completed"


with ThreadPoolExecutor(max_workers=3) as executor:
    results = executor.map(task, [1, 2, 3])
    for result in results:
        print(result)
print("All Task Finished!")
