def box(a, b, c):
    return a * b * c, 2 * (a * b + b * c + a * c)


def main():
    volume, area = box(5, 4, 3)
    print(f"Об'єм: {volume}, Площа поверхні: {area}")


if __name__ == "__main__":
    main()
