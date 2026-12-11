import math


def heron(a, b, c):
    if min(a, b, c) <= 0:
        return None
    p = (a + b + c) / 2
    radicand = p * (p - a) * (p - b) * (p - c)
    if radicand < -1e-9:
        return None
    return math.sqrt(max(radicand, 0.0))


def main():
    for sides in ((3, 4, 5), (1, 2, 3), (1, 1, 5)):
        area = heron(*sides)
        print(sides, "трикутник не існує" if area is None else f"S = {area:.4f}")


if __name__ == "__main__":
    main()
