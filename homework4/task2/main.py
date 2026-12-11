def analyze(number):
    return {
        "binary": bin(number),
        "even": number & 1 == 0,
        "power_of_two": number > 0 and number & (number - 1) == 0,
        "ones": bin(number).count("1"),
        "lowest_bit": number & -number,
    }


def main():
    print(analyze(40))
    print(analyze(64))
    print(analyze(7))


if __name__ == "__main__":
    main()
