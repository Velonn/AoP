def digital_root(n):
    n = abs(n)
    if n < 10:
        return n
    return digital_root(n % 10 + digital_root(n // 10))


def main():
    print(f"Цифровий корінь: {digital_root(9875)}")


if __name__ == "__main__":
    main()
