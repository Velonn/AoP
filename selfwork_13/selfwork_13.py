def lower_bound(items, target):
    left, right = 0, len(items)
    while left < right:
        middle = (left + right) // 2
        if items[middle] < target:
            left = middle + 1
        else:
            right = middle
    return left


def upper_bound(items, target):
    left, right = 0, len(items)
    while left < right:
        middle = (left + right) // 2
        if items[middle] <= target:
            left = middle + 1
        else:
            right = middle
    return left


def count_occurrences(arr, target):
    return upper_bound(arr, target) - lower_bound(arr, target)


def main():
    print(f"Кількість входжень: {count_occurrences([1, 2, 4, 4, 4, 5, 6, 8, 9], 4)}")


if __name__ == "__main__":
    main()
