import multiprocessing


def increase(counter):
    for _ in range(500):
        with counter.get_lock():
            counter += 1


if __name__ == "__main__":
    counter = multiprocessing.Value("i", 0)
    p1 = multiprocessing.Process(target=increase, args=(counter,))

    p2 = multiprocessing.Process(target=increase, args=(counter,))

    p1.start()
    p2.start()
    p1.join()
    p2.join()
    print("Final Counter :", counter)
