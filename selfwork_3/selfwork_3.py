import math


def triangle(a, b):
    c = math.sqrt(a * a + b * b)
    return c, a + b + c


def main():
    c, perimeter = triangle(3.0, 4.0)
    matches = math.isclose(c, 5.0, rel_tol=0.0, abs_tol=1e-6)
    print(f"Гіпотенуза: {c}, Периметр: {perimeter}, Збігається: {matches}")


if __name__ == "__main__":
    main()
