def classify(text):
    result = {"upper": 0, "lower": 0, "digits": 0, "spaces": 0, "other": 0}
    for char in text:
        code = ord(char)
        if 65 <= code <= 90:
            result["upper"] += 1
        elif 97 <= code <= 122:
            result["lower"] += 1
        elif 48 <= code <= 57:
            result["digits"] += 1
        elif code == 32:
            result["spaces"] += 1
        else:
            result["other"] += 1
    return result


def main():
    print(classify("Hello World 2026!"))


if __name__ == "__main__":
    main()
