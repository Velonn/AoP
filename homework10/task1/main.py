def power(base, exponent):
    if exponent < 0:
        return 1 / power(base, -exponent)
    if exponent == 0:
        return 1
    half = power(base, exponent // 2)
    if exponent % 2 == 0:
        return half * half
    return half * half * base


def main():
    for base, exponent in ((2, 10), (3, 5), (2, -3)):
        print(f"{base}^{exponent} = {power(base, exponent)}")


if __name__ == "__main__":
    main()
