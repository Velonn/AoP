import time


def intersect_slow(first, second):
    result = []
    for value in first:
        if value in second and value not in result:
            result.append(value)
    return result


def intersect_fast(first, second):
    lookup = set(second)
    result = []
    for value in first:
        if value in lookup:
            result.append(value)
            lookup.remove(value)
    return result


def main():
    for size in (1_000, 5_000, 10_000):
        a = list(range(size))
        b = list(range(size // 2, size + size // 2))
        timings = []
        answers = []
        for function in (intersect_slow, intersect_fast):
            start = time.perf_counter()
            answers.append(function(a, b))
            timings.append(time.perf_counter() - start)
        assert answers[0] == answers[1]
        print(f"N={size:>6}  O(N*M): {timings[0]:.5f} с  O(N+M): {timings[1]:.5f} с")


if __name__ == "__main__":
    main()
