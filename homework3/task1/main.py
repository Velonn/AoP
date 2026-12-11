import math


def is_receipt_valid(prices, declared_total):
    return math.isclose(sum(prices), declared_total, rel_tol=0.0, abs_tol=1e-9)


def main():
    print(is_receipt_valid([0.1, 0.2], 0.3))
    print(is_receipt_valid([19.99, 5.01], 25.0))
    print(is_receipt_valid([10.0, 5.0], 15.01))


if __name__ == "__main__":
    main()
