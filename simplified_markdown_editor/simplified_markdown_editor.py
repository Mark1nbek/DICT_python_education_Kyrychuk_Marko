FORMATTERS = {
    "plain", "bold", "italic", "header", "link",
    "inline-code", "ordered-list", "unordered-list", "new-line", "line-break",
}


def read_header(current):
    while True:
        try:
            level = int(input("Level: "))
        except ValueError:
            print("The level should be within the range of 1 to 6")
            continue
        if 1 <= level <= 6:
            break
        print("The level should be within the range of 1 to 6")
    text = input("Text: ")
    prefix = "\n" if current and not current.endswith("\n") else ""
    return f"{prefix}{'#' * level} {text}\n"


def read_list(ordered):
    while True:
        try:
            rows = int(input("Number of rows: "))
        except ValueError:
            print("The number of rows should be greater than zero")
            continue
        if rows > 0:
            break
        print("The number of rows should be greater than zero")
    lines = []
    for i in range(1, rows + 1):
        text = input(f"Row #{i}: ")
        marker = f"{i}." if ordered else "*"
        lines.append(f"{marker} {text}\n")
    return "".join(lines)


def main():
    result = ""
    while True:
        cmd = input("Choose a formatter: ").strip()
        if cmd == "!help":
            print("Available formatters: plain bold italic header link inline-code ordered-list unordered-list new-line")
            print("Special commands: !help !done")
            continue
        if cmd == "!done":
            with open("output.md", "w", encoding="utf-8") as f:
                f.write(result)
            break
        if cmd not in FORMATTERS:
            print("Unknown formatting type or command")
            continue

        if cmd == "plain":
            result += input("Text: ")
        elif cmd == "bold":
            result += f"**{input('Text: ')}**"
        elif cmd == "italic":
            result += f"*{input('Text: ')}*"
        elif cmd == "inline-code":
            result += f"`{input('Text: ')}`"
        elif cmd == "link":
            label = input("Label: ")
            url = input("URL: ")
            result += f"[{label}]({url})"
        elif cmd == "header":
            result += read_header(result)
        elif cmd in ("new-line", "line-break"):
            result += "\n"
        elif cmd == "ordered-list":
            result += read_list(True)
        elif cmd == "unordered-list":
            result += read_list(False)

        print(result)


if __name__ == "__main__":
    main()
