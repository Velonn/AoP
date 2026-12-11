def min_max(numbers):
    smallest = largest = numbers[0]
    for value in numbers:
        if value < smallest:
            smallest = value
        elif value > largest:
            largest = value
    return smallest, largest


def main():
    smallest, largest = min_max([12, 45, 2, 89, 34, 6, 90, 23])
    print(f"Мінімум: {smallest}, Максимум: {largest}, Різниця: {largest - smallest}")


if __name__ == "__main__":
    main()
