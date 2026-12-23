import os
import random


def load_rating(name):
    if not os.path.exists("rating.txt"):
        return 0
    with open("rating.txt", encoding="utf-8") as f:
        for line in f:
            parts = line.split()
            if len(parts) == 2 and parts[0] == name:
                return int(parts[1])
    return 0


def read_options():
    raw = input().strip()
    if not raw:
        return ["rock", "paper", "scissors"]
    return [item.strip() for item in raw.split(",") if item.strip()]


def judge(options, user, comp):
    if user == comp:
        return "draw"
    idx = options.index(user)
    rotated = options[idx + 1:] + options[:idx]
    half = len(rotated) // 2
    winners = set(rotated[:half])
    return "lose" if comp in winners else "win"


def main():
    name = input("Enter your name: ").strip()
    print(f"Hello, {name}")
    score = load_rating(name)
    options = read_options()
    print("Okay, let's start")

    while True:
        user = input().strip()
        if user == "!exit":
            print("Bye!")
            break
        if user == "!rating":
            print(f"Your rating: {score}")
            continue
        if user not in options:
            print("Invalid input")
            continue

        comp = random.choice(options)
        outcome = judge(options, user, comp)
        if outcome == "draw":
            print(f"There is a draw ({comp})")
            score += 50
        elif outcome == "lose":
            print(f"Sorry, but the computer chose {comp}")
        else:
            print(f"Well done. The computer chose {comp} and failed")
            score += 100


if __name__ == "__main__":
    main()
