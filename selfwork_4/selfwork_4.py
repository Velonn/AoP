def is_bit_set(number, position):
    return number & (1 << position) != 0


def main():
    number = 13
    print(f"3-й біт увімкнений: {is_bit_set(number, 3)}, Число * 8: {number << 3}")


if __name__ == "__main__":
    main()
