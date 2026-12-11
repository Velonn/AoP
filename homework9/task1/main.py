def validate(grades):
    if not grades or any(not 0 <= g <= 100 for g in grades):
        raise ValueError("оцінки мають бути в межах 0-100")


def average(grades):
    return sum(grades) / len(grades)


def letter(score):
    for border, mark in ((90, "A"), (82, "B"), (74, "C"), (64, "D"), (60, "E")):
        if score >= border:
            return mark
    return "F"


def report(name, grades):
    validate(grades)
    score = average(grades)
    return f"{name}: {score:.1f} ({letter(score)})"


def main():
    assert average([80, 100]) == 90
    assert letter(59) == "F"
    print(report("Студент 1", [95, 90, 92]))
    print(report("Студент 2", [60, 70, 65]))


if __name__ == "__main__":
    main()
