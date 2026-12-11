import time


def measure(container, target):
    start = time.perf_counter()
    found = target in container
    elapsed = time.perf_counter() - start
    assert found
    return elapsed


def main():
    n = 500_000
    data = list(range(n))
    lookup = set(data)
    print(f"List search: {measure(data, n - 1):.6f} сек, "
          f"Set search: {measure(lookup, n - 1):.6f} сек")


if __name__ == "__main__":
    main()
