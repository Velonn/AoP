def reverse_number(number):
    hundreds = number // 100
    tens = number // 10 % 10
    units = number % 10
    return units * 100 + tens * 10 + hundreds


def main():
    for value in (123, 905, 120):
        print(f"{value} -> {reverse_number(value)}")


if __name__ == "__main__":
    main()
