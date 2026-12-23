def print_grid(grid):
    print("---------")
    for row in grid:
        print(f"| {row[0]} {row[1]} {row[2]} |")
    print("---------")


def has_winner(grid, mark):
    for i in range(3):
        if grid[i][0] == grid[i][1] == grid[i][2] == mark:
            return True
        if grid[0][i] == grid[1][i] == grid[2][i] == mark:
            return True
    return (
        grid[0][0] == grid[1][1] == grid[2][2] == mark
        or grid[0][2] == grid[1][1] == grid[2][0] == mark
    )


def read_move(grid):
    while True:
        parts = input("Enter the coordinates: ").split()
        if len(parts) != 2:
            print("You should enter numbers!")
            continue
        try:
            row, col = int(parts[0]), int(parts[1])
        except ValueError:
            print("You should enter numbers!")
            continue
        if not (1 <= row <= 3 and 1 <= col <= 3):
            print("Coordinates should be from 1 to 3!")
            continue
        if grid[row - 1][col - 1] != " ":
            print("This cell is occupied! Choose another one!")
            continue
        return row - 1, col - 1


def main():
    grid = [[" " for _ in range(3)] for _ in range(3)]
    player = "X"
    moves = 0
    print_grid(grid)

    while True:
        r, c = read_move(grid)
        grid[r][c] = player
        moves += 1
        print_grid(grid)
        if has_winner(grid, player):
            print(f"{player} wins")
            break
        if moves == 9:
            print("Draw")
            break
        player = "O" if player == "X" else "X"


if __name__ == "__main__":
    main()
