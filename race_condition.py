import threading

counter = 10


def increment():
    global counter

    temp = counter  # Read
    temp += 1  # Update
    counter = temp  # Write


t1 = threading.Thread(target=increment)
t2 = threading.Thread(target=increment)

t1.start()
t2.start()

t1.join()
t2.join()

print("Final Counter:", counter)
