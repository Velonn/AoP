def counting_sort(items):
    if not items:
        return []
    low = min(items)
    counts = [0] * (max(items) - low + 1)
    for value in items:
        counts[value - low] += 1
    for i in range(1, len(counts)):
        counts[i] += counts[i - 1]
    result = [0] * len(items)
    for value in reversed(items):
        counts[value - low] -= 1
        result[counts[value - low]] = value
    return result


def main():
    print(counting_sort([4, 2, -1, 2, 8, 3, 3, 1]))
    print(counting_sort([]))


if __name__ == "__main__":
    main()
