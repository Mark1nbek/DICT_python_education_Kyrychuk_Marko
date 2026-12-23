import random


def clean_share(total, people):
    value = round(total / people, 2)
    return int(value) if value.is_integer() else value


def main():
    print("Enter the number of friends joining (including you):")
    try:
        count = int(input())
    except ValueError:
        print("No one is joining for the party")
        return

    if count <= 0:
        print("No one is joining for the party")
        return

    print("Enter the name of every friend (including you), each on a new line:")
    names = [input() for _ in range(count)]
    print("Enter the total amount:")
    total = float(input())

    print('Do you want to use the "Who is lucky?" feature? Write Yes/No:')
    answer = input().strip()

    if answer == "Yes" and count > 1:
        lucky = random.choice(names)
        print(f"{lucky} is the lucky one!")
        share = clean_share(total, count - 1)
        friends = {name: (0 if name == lucky else share) for name in names}
    else:
        print("No one is going to be lucky")
        share = clean_share(total, count)
        friends = {name: share for name in names}

    print(friends)


if __name__ == "__main__":
    main()
