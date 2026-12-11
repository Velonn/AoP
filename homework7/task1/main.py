def multiplication_table(size):
    for row in range(1, size + 1):
        total = 0
        for column in range(1, size + 1):
            print(f"{row * column:4}", end="")
            total += row
            assert total == row * column
        print()


def main():
    multiplication_table(9)


if __name__ == "__main__":
    main()
