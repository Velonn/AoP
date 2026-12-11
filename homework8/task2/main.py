def build_prefix(values):
    prefix = [0]
    for value in values:
        prefix.append(prefix[-1] + value)
    return prefix


def range_sum(prefix, left, right):
    return prefix[right + 1] - prefix[left]


def main():
    usage = [5, 7, 3, 9, 4, 6, 8]
    prefix = build_prefix(usage)
    for left, right in ((0, 2), (2, 4), (0, 6)):
        print(f"Дні {left + 1}-{right + 1}: {range_sum(prefix, left, right)} кВт·год")


if __name__ == "__main__":
    main()
