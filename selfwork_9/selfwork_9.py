def calculate_discount(price, discount_percent):
    if price < 0 or not 0 <= discount_percent <= 100:
        raise ValueError("некоректні аргументи")
    return price * (100 - discount_percent) / 100


def run_tests():
    assert calculate_discount(200.0, 15.0) == 170.0
    assert calculate_discount(100.0, 0.0) == 100.0
    assert calculate_discount(100.0, 100.0) == 0.0
    for args in ((-1.0, 10.0), (10.0, -1.0), (10.0, 101.0)):
        try:
            calculate_discount(*args)
        except ValueError:
            continue
        raise AssertionError(f"немає ValueError для {args}")


def main():
    run_tests()
    print(f"{calculate_discount(200.0, 15.0)} (автотести пройшли успішно)")


if __name__ == "__main__":
    main()
