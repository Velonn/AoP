def analyze(numbers):
    if not numbers:
        return None
    smallest = largest = numbers[0]
    total = count = 0
    for value in numbers:
        if value < smallest:
            smallest = value
        if value > largest:
            largest = value
        total += value
        count += 1
    return smallest, largest, total, count, total / count


def main():
    print(analyze([5, -2, 9, 0, 3]))
    print(analyze([]))


if __name__ == "__main__":
    main()
