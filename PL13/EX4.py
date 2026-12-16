import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))

if not os.path.exists("sample.txt"):
    with open("sample.txt", "w", encoding="utf-8") as f:
        f.write(
            "Python is great.\n"
            "Learning Python is fun.\n"
            "I enjoy programming.\n"
            "Python is versatile.\n"
        )

target_word = "Python"
count = 0
with open("sample.txt", "r", encoding="utf-8") as file:
    for line in file:
        words = [w.strip(".,!?;:\"'()[]{}") for w in line.split()]
        if target_word in words:
            count += 1

print(f'Lines containing "{target_word}": {count}')
