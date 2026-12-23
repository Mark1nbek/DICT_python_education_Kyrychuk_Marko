import random

WORDS = ["python", "java", "javascript", "php"]


def play_round():
    secret = random.choice(WORDS)
    hidden = ["-"] * len(secret)
    tried = set()
    lives = 8

    while lives > 0:
        print()
        print("".join(hidden))
        letter = input("Input a letter: ")
        if len(letter) != 1:
            print("You should input a single letter")
            continue
        if not ("a" <= letter <= "z"):
            print("Please enter a lowercase English letter")
            continue
        if letter in tried:
            print("You've already guessed this letter")
            continue
        tried.add(letter)
        if letter in secret:
            for i, ch in enumerate(secret):
                if ch == letter:
                    hidden[i] = letter
            if "".join(hidden) == secret:
                print(f"You guessed the word {secret}!")
                print("You survived!")
                return
        else:
            print("That letter doesn't appear in the word")
            lives -= 1

    print("You lost!")


def main():
    print("HANGMAN")
    while True:
        cmd = input('Type "play" to play the game, "exit" to quit: ').strip()
        if cmd == "play":
            play_round()
        elif cmd == "exit":
            break


if __name__ == "__main__":
    main()
