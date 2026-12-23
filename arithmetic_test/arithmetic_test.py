import random

LEVELS = {
    1: "simple operations with numbers 2-9",
    2: "integral squares of 11-29",
}


def choose_level():
    while True:
        print("Which level do you want? Enter a number:")
        print(f"1 - {LEVELS[1]}")
        print(f"2 - {LEVELS[2]}")
        raw = input().strip()
        if raw in ("1", "2"):
            return int(raw)
        print("Incorrect format.")


def read_answer():
    while True:
        try:
            return int(input())
        except ValueError:
            print("Incorrect format.")


def make_task(level):
    if level == 1:
        a = random.randint(2, 9)
        b = random.randint(2, 9)
        op = random.choice(["+", "-", "*"])
        expected = a + b if op == "+" else (a - b if op == "-" else a * b)
        return f"{a} {op} {b}", expected
    n = random.randint(11, 29)
    return str(n), n * n


def main():
    level = choose_level()
    score = 0

    for _ in range(5):
        question, expected = make_task(level)
        print(question)
        if read_answer() == expected:
            print("Right!")
            score += 1
        else:
            print("Wrong!")

    print(f"Your mark is {score}/5. Would you like to save the result? Enter yes or no.")
    save = input().strip()
    if save in ("yes", "YES", "y", "Yes"):
        print("What is your name?")
        name = input().strip()
        with open("results.txt", "a", encoding="utf-8") as f:
            f.write(f"{name}: {score}/5 in level {level} ({LEVELS[level]}).\n")
        print('The results are saved in "results.txt".')


if __name__ == "__main__":
    main()
