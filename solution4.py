
print("\nProblem 4A: Type conversion")
expressions = [
    ('int("7") + 3.5', int("7") + 3.5),
    ('str(10) * 3', str(10) * 3),
    ('bool(""), bool(" ")', (bool(""), bool(" "))),
    ('int(3.99)', int(3.99)),
    ('float("1e3")', float("1e3")),
    ('int(True) + float("2.5")', int(True) + float("2.5")),
    ('round(2.5), round(3.5)', (round(2.5), round(3.5))),
    ('type(10 / 2)', type(10 / 2).__name__),
]
for expression, result in expressions:
    print(f"{expression} -> {result}")


def safe_int(text):
    try:
        return int(float(text.strip()))
    except (ValueError, OverflowError):
        return None

for sample in ["42", " -8 ", "3.9", "abc", ""]:
    print(repr(sample), "->", safe_int(sample))

try:
    first_text = input("Enter the first number: ")
    second_text = input("Enter the second number: ")
    first_number = safe_int(first_text)
    second_number = safe_int(second_text)

    if first_number is None or second_number is None:
        print("Please enter valid numbers.")
    else:
        print("Sum:", first_number + second_number)
except EOFError:
    print("Input skipped.")
