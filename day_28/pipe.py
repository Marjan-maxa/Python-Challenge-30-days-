import multiprocessing


def child_process(connection):
    connection.send("We meet together in Campus!")
    connection.close()


if __name__ == "__main__":
    parent_connec, child_conc = multiprocessing.Pipe()
    process = multiprocessing.Process(target=child_process, args=(child_conc,))
    process.start()
    messsage = parent_connec.recv()
    process.join()
    print(messsage)
    parent_connec.close()
