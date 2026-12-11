def kadane(arr):
    best = current = arr[0]
    start = best_start = best_end = 0
    for i in range(1, len(arr)):
        if current < 0:
            current = arr[i]
            start = i
        else:
            current += arr[i]
        if current > best:
            best, best_start, best_end = current, start, i
    return best, arr[best_start:best_end + 1]


def main():
    total, part = kadane([-2, 1, -3, 4, -1, 2, 1, -5, 4])
    print(f"Максимальна сума підмасиву {part}: {total}")


if __name__ == "__main__":
    main()
