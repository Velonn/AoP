def bubble_sort(items):
    data = items[:]
    for end in range(len(data) - 1, 0, -1):
        swapped = False
        for i in range(end):
            if data[i] > data[i + 1]:
                data[i], data[i + 1] = data[i + 1], data[i]
                swapped = True
        if not swapped:
            break
    return data


def main():
    print(bubble_sort([64, 34, 25, 12, 22, 11, 90]))
    print(bubble_sort([]))


if __name__ == "__main__":
    main()
