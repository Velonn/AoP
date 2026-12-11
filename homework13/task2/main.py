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


def count(items, target):
    return upper_bound(items, target) - lower_bound(items, target)


def main():
    data = [1, 2, 2, 2, 3, 5, 5]
    for target in (2, 5, 4):
        print(target, "->", count(data, target))


if __name__ == "__main__":
    main()
