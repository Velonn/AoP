def binary_search(items, target):
    left, right = 0, len(items) - 1
    while left <= right:
        middle = left + (right - left) // 2
        if items[middle] == target:
            return middle
        if items[middle] < target:
            left = middle + 1
        else:
            right = middle - 1
    return -1


def main():
    data = [1, 3, 5, 7, 9, 11]
    for target in (7, 1, 11, 4):
        print(target, "->", binary_search(data, target))


if __name__ == "__main__":
    main()
