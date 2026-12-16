import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))

if not os.path.exists("matrix.txt"):
    with open("matrix.txt", "w", encoding="utf-8") as f:
        f.write("1 2 3\n4 5 6\n7 8 9\n")

matrix = []
with open("matrix.txt", "r", encoding="utf-8") as infile:
    for line in infile:
        parts = line.split()
        if len(parts) > 0:
            row = []
            for p in parts:
                row.append(int(p))
            matrix.append(row)

rows = len(matrix)
cols = len(matrix[0]) if rows > 0 else 0
transposed = []
for c in range(cols):
    new_row = []
    for r in range(rows):
        new_row.append(matrix[r][c])
    transposed.append(new_row)

out_lines = []
for row in transposed:
    out_lines.append(" ".join(str(val) for val in row))

with open("transpose.txt", "w", encoding="utf-8") as outfile:
    outfile.write("\n".join(out_lines))

with open("transpose.txt", "r", encoding="utf-8") as outfile:
    print(outfile.read())
