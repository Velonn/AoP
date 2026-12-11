RATES = {"UAH": 1.0, "USD": 41.5, "EUR": 45.0}


def convert(amount, source, target="UAH"):
    if amount < 0:
        raise ValueError("сума не може бути від'ємною")
    if source not in RATES or target not in RATES:
        raise ValueError("невідома валюта")
    return round(amount * RATES[source] / RATES[target], 2)


def main():
    assert convert(10, "USD") == 415.0
    print("Курси умовні")
    print(convert(100, "USD"))
    print(convert(900, "UAH", target="EUR"))
    for args in ((-5, "USD"), (5, "XXX")):
        try:
            convert(*args)
        except ValueError as error:
            print("Помилка:", error)


if __name__ == "__main__":
    main()
