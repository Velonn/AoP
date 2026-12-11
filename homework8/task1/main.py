def window_analysis(prices, k):
    if not 0 < k <= len(prices):
        raise ValueError("некоректний розмір вікна")
    window = sum(prices[:k])
    averages = [window / k]
    for i in range(k, len(prices)):
        window += prices[i] - prices[i - k]
        averages.append(window / k)
    return averages


def max_jump(prices):
    return max((abs(b - a) for a, b in zip(prices, prices[1:])), default=0)


def main():
    data = [100, 104, 101, 110, 108, 115]
    averages = window_analysis(data, 3)
    print("Ковзні середні:", [round(value, 2) for value in averages])
    print("Найкраще вікно:", round(max(averages), 2))
    print("Найбільше коливання:", max_jump(data))


if __name__ == "__main__":
    main()
