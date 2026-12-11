def fibonacci(n):
    if n < 0:
        raise ValueError("n має бути невід'ємним")
    current, following = 0, 1
    step = 0
    while step < n:
        current, following = following, current + following
        step += 1
    return current


def main():
    for n in (0, 1, 10, 50):
        print(f"F({n}) = {fibonacci(n)}")


if __name__ == "__main__":
    main()
