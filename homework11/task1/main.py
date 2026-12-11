import time


def measure(container, target, repeats=200):
    start = time.perf_counter()
    for _ in range(repeats):
        assert target not in container
    return time.perf_counter() - start


def main():
    for size in (1_000, 10_000, 100_000):
        data = list(range(size))
        print(f"N={size:>7}  list: {measure(data, -1):.6f} с  set: {measure(set(data), -1):.6f} с")


if __name__ == "__main__":
    main()
