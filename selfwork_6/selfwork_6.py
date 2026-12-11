def encrypt(text, shift):
    result = ""
    for char in text:
        result += chr((ord(char) - ord("a") + shift) % 26 + ord("a"))
    return result


def main():
    print(f'Зашифрований текст: "{encrypt("hello", 3)}"')


if __name__ == "__main__":
    main()
