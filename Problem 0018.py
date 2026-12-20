def maximum_path(triangle: list[list[int]]) -> tuple[int, list[int]]:
    """Return the largest top-to-bottom total and its path in a number triangle."""
    if not triangle:
        raise ValueError("The triangle must contain at least one row.")

    for row_index, row in enumerate(triangle):
        if len(row) != row_index + 1:
            raise ValueError(
                f"Row {row_index + 1} must contain {row_index + 1} numbers."
            )

    best_totals = triangle[-1].copy()
    next_columns = [[0] * len(row) for row in triangle[:-1]]

    for row_index in range(len(triangle) - 2, -1, -1):
        for column, value in enumerate(triangle[row_index]):
            if best_totals[column] >= best_totals[column + 1]:
                next_column = column
            else:
                next_column = column + 1
            next_columns[row_index][column] = next_column
            best_totals[column] = value + best_totals[next_column]

    path = [triangle[0][0]]
    column = 0
    for row_index in range(len(triangle) - 1):
        column = next_columns[row_index][column]
        path.append(triangle[row_index + 1][column])

    return best_totals[0], path


def main() -> None:
    print("Enter each row of the number triangle, with numbers separated by spaces.")
    print("Press Enter on a blank row when you are done.")

    triangle = []
    row_number = 1
    while True:
        try:
            line = input(f"Row {row_number}: ")
        except EOFError:
            break

        if not line.strip():
            break

        try:
            row = [int(number) for number in line.split()]
        except ValueError:
            print("Please enter whole numbers separated by spaces.")
            continue

        if len(row) != row_number:
            print(f"Please enter exactly {row_number} number(s) in this row.")
            continue

        triangle.append(row)
        row_number += 1

    if not triangle:
        print("No number triangle was entered.")
        return

    total, path = maximum_path(triangle)
    print(f"Maximum total: {total}")
    print("Path: " + " + ".join(str(number) for number in path))


if __name__ == "__main__":
    main()
