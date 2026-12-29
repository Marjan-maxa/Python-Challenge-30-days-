from concurrent.futures import ProcessPoolExecutor


def calculate_square(number):
    return number**2


if __name__ == "__main__":
    numbers = [1, 2, 3, 4, 5]
    with ProcessPoolExecutor(max_workers=3) as executor:
        results = executor.map(calculate_square, numbers)
        for result in results:
            print(result)
    print("All Task Completed !")
