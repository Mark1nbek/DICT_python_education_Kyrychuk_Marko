import random


def read_initial_pencils():
    print("How many pencils would you like to use:")
    while True:
        raw = input()
        if not raw.isdigit():
            print("The number of pencils should be numeric")
            continue
        pencils = int(raw)
        if pencils == 0:
            print("The number of pencils should be positive")
            continue
        return pencils


def read_first_player():
    print("Who will be the first (John, Jack):")
    while True:
        player = input().strip()
        if player in ("John", "Jack"):
            return player
        print("Choose between 'John' and 'Jack'")


def read_human_move(pencils):
    while True:
        move = input().strip()
        if move not in ("1", "2", "3"):
            print("Possible values: '1', '2' or '3'")
            continue
        taken = int(move)
        if taken > pencils:
            print("Too many pencils were taken")
            continue
        return taken


def bot_move(pencils):
    if pencils == 1:
        return 1
    rem = pencils % 4
    if rem == 0:
        return 3
    if rem == 3:
        return 2
    if rem == 2:
        return 1
    return random.randint(1, 3)


def main():
    pencils = read_initial_pencils()
    current = read_first_player()

    while pencils > 0:
        print("|" * pencils)
        if current == "Jack":
            print("Jack's turn:")
            taken = bot_move(pencils)
            print(taken)
        else:
            print("John's turn!")
            taken = read_human_move(pencils)
        pencils -= taken
        current = "Jack" if current == "John" else "John"

    print(f"{current} won!")


if __name__ == "__main__":
    main()
