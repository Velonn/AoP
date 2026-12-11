def primes_up_to(n):
    primes = []
    for number in range(2, n + 1):
        for divisor in range(2, int(number ** 0.5) + 1):
            if number % divisor == 0:
                break
        else:
            primes.append(number)
    return primes


def main():
    n = 30
    primes = primes_up_to(n)
    expression = "+".join(map(str, primes))
    print(f"Сума простих чисел від 2 до {n} ({expression}): {sum(primes)}")


if __name__ == "__main__":
    main()
