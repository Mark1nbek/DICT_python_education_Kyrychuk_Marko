def read_matrix(size_prompt, matrix_prompt):
    rows, cols = map(int, input(f"Enter {size_prompt}: ").split())
    print(f"Enter {matrix_prompt}:")
    return [list(map(float, input().split())) for _ in range(rows)]


def format_num(v, round_two=False):
    if abs(v) < 1e-12:
        v = 0.0
    if abs(v - round(v)) < 1e-9:
        return str(int(round(v)))
    if not round_two:
        return str(v)
    rounded = round(v, 2)
    if abs(rounded) < 1e-12:
        return "0"
    if abs(rounded - round(rounded)) < 1e-9:
        return str(int(round(rounded)))
    return f"{rounded:.2f}"


def print_matrix(m, round_two=False):
    print("The result is:")
    for row in m:
        print(" ".join(format_num(v, round_two) for v in row))


def add_matrices(a, b):
    if len(a) != len(b) or len(a[0]) != len(b[0]):
        return None
    return [[a[i][j] + b[i][j] for j in range(len(a[0]))] for i in range(len(a))]


def scale_matrix(a, k):
    return [[v * k for v in row] for row in a]


def multiply_matrices(a, b):
    if len(a[0]) != len(b):
        return None
    return [
        [sum(a[i][t] * b[t][j] for t in range(len(b))) for j in range(len(b[0]))]
        for i in range(len(a))
    ]


def transpose_matrix(m, mode):
    r, c = len(m), len(m[0])
    if mode == "1":
        return [[m[i][j] for i in range(r)] for j in range(c)]
    if mode == "2":
        return [[m[r - 1 - i][c - 1 - j] for i in range(r)] for j in range(c)]
    if mode == "3":
        return [row[::-1] for row in m]
    return m[::-1]


def minor(m, skip_r, skip_c):
    return [
        [m[i][j] for j in range(len(m)) if j != skip_c]
        for i in range(len(m))
        if i != skip_r
    ]


def determinant(m):
    n = len(m)
    if n == 1:
        return m[0][0]
    if n == 2:
        return m[0][0] * m[1][1] - m[0][1] * m[1][0]
    total = 0.0
    for j in range(n):
        sign = 1 if j % 2 == 0 else -1
        total += sign * m[0][j] * determinant(minor(m, 0, j))
    return total


def inverse_matrix(m):
    if len(m) != len(m[0]):
        return None
    det = determinant(m)
    if abs(det) < 1e-12:
        return None
    n = len(m)
    if n == 1:
        return [[1.0 / det]]
    cofactors = [
        [((1 if (i + j) % 2 == 0 else -1) * determinant(minor(m, i, j))) for j in range(n)]
        for i in range(n)
    ]
    adj = transpose_matrix(cofactors, "1")
    return scale_matrix(adj, 1.0 / det)


def main():
    while True:
        print("1. Add matrices")
        print("2. Multiply matrix by a constant")
        print("3. Multiply matrices")
        print("4. Transpose matrix")
        print("5. Calculate a determinant")
        print("6. Inverse matrix")
        print("0. Exit")
        choice = input("Your choice: ").strip()
        if choice == "0":
            break
        if choice == "1":
            a = read_matrix("size of first matrix", "first matrix")
            b = read_matrix("size of second matrix", "second matrix")
            res = add_matrices(a, b)
            if res is None:
                print("The operation cannot be performed.")
            else:
                print_matrix(res)
        elif choice == "2":
            a = read_matrix("size of matrix", "matrix")
            k = float(input("Enter constant: "))
            print_matrix(scale_matrix(a, k))
        elif choice == "3":
            a = read_matrix("size of first matrix", "first matrix")
            b = read_matrix("size of second matrix", "second matrix")
            res = multiply_matrices(a, b)
            if res is None:
                print("The operation cannot be performed.")
            else:
                print_matrix(res)
        elif choice == "4":
            print("1. Main diagonal")
            print("2. Side diagonal")
            print("3. Vertical line")
            print("4. Horizontal line")
            mode = input("Your choice: ").strip()
            a = read_matrix("matrix size", "matrix")
            print_matrix(transpose_matrix(a, mode))
        elif choice == "5":
            a = read_matrix("matrix size", "matrix")
            if len(a) != len(a[0]):
                print("The operation cannot be performed.")
            else:
                print("The result is:")
                print(format_num(determinant(a)))
        elif choice == "6":
            a = read_matrix("matrix size", "matrix")
            inv = inverse_matrix(a)
            if inv is None:
                print("This matrix doesn't have an inverse.")
            else:
                print_matrix(inv, round_two=True)


if __name__ == "__main__":
    main()
