import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))

lines = []
print("Enter lines of text (press Enter on an empty line to stop):")
while True:
    line = input()
    if line == "":
        break
    lines.append(line)

with open("user_text.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(lines))

with open("user_text.txt", "r", encoding="utf-8") as file:
    print(file.read())
