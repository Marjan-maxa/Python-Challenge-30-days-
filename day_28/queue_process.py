import multiprocessing


def send_message(queue):
    queue.put("Hello Frend ,What are you doing now?")


if __name__ == "__main__":
    queue = multiprocessing.Queue()
    process = multiprocessing.Process(target=send_message, args=(queue,))
    process.start()
    process.join()
    message = queue.get()
    print("Receiver :", message)
