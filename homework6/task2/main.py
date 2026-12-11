def to_lower(char):
    if "A" <= char <= "Z":
        return chr(ord(char) + 32)
    return char


def is_palindrome(text):
    left, right = 0, len(text) - 1
    while left < right:
        if to_lower(text[left]) != to_lower(text[right]):
            return False
        left += 1
        right -= 1
    return True


def main():
    for value in ("Level", "RaceCar", "Python"):
        print(value, is_palindrome(value))


if __name__ == "__main__":
    main()
