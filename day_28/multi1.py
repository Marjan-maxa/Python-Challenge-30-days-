# import multiprocessing
# import time


# def calculate(number):
#     print(f"Calculating :{number}")
#     time.sleep(2)
#     result = number**2
#     print(f"Square of {number}:{result}")


# if __name__ == "__main__":
#     processes = []
#     for number in range(1, 4):
#         process = multiprocessing.Process(target=calculate, args=(number,))
#         processes.append(process)
#         process.start()

#     for process in processes:
#         process.join()
#     print("All Process Comleted!")


import multiprocessing
import time


def task():
    time.sleep(1)


if __name__ == "__main__":

    process = multiprocessing.Process(target=task)

    process.start()

    print("Process Id :", process.pid)
    print("Is Alive :", process.is_alive())
    process.join()
    print("Is Alive :", process.is_alive())
    print("Process Id :", process.pid)
    print("Exit Code :", process.exitcode)
