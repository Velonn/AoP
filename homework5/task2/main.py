def reverse_in_place(items):
    left, right = 0, len(items) - 1
    while left < right:
        items[left], items[right] = items[right], items[left]
        left += 1
        right -= 1


def main():
    for data in ([1, 2, 3, 4, 5], [1, 2], []):
        print(data, end=" -> ")
        reverse_in_place(data)
        print(data)


if __name__ == "__main__":
    main()
