def sum_of_squares(number):
    hundreds = number // 100
    tens = number // 10 % 10
    units = number % 10
    return hundreds ** 2 + tens ** 2 + units ** 2


def main():
    number = 245
    digits = (number // 100, number // 10 % 10, number % 10)
    expression = " + ".join(f"{digit}^2" for digit in digits)
    print(f"Сума квадратів цифр ({expression}): {sum_of_squares(number)}")


if __name__ == "__main__":
    main()
