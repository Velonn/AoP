def split_seconds(total):
    return total // 60, total % 60


def main():
    total_seconds = 367
    minutes, seconds = split_seconds(total_seconds)
    print(f"{total_seconds} с = {minutes} хв {seconds} с")


if __name__ == "__main__":
    main()
