def horner(bits):
    result = 0
    for bit in bits:
        result = result * 2 + int(bit)
    return result


def main():
    for value in ("1011", "0000", "1111"):
        print(f"{value} (2) = {horner(value)} (10)")


if __name__ == "__main__":
    main()
