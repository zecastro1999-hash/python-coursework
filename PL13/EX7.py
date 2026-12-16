def is_valid_sudoku_row(row):
    if len(row) != 9:
        return False
    seen = set()
    for num in row:
        if num < 1 or num > 9 or num in seen:
            return False
        seen.add(num)
    return True


valid_row = [5, 3, 4, 6, 7, 8, 9, 1, 2]
print(f"Valid row: {is_valid_sudoku_row(valid_row)}")

invalid_row = [5, 3, 4, 6, 7, 8, 9, 1, 1]
print(f"Valid row: {is_valid_sudoku_row(invalid_row)}")
