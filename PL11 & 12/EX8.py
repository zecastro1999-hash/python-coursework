import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))


def analyze_file(filename):
    with open(filename, "r", encoding="utf-8") as file:
        content = file.read()

    if content == "":
        num_lines = 0
    else:
        num_lines = len(content.splitlines())
    num_words = len(content.split())
    num_chars = len(content)

    print(f"File contains {num_lines} lines, {num_words} words, and {num_chars} characters.")


if not os.path.exists("user_text.txt"):
    with open("user_text.txt", "w", encoding="utf-8") as f:
        f.write("Hello, this is line 1.\nAnd this is line 2.")

analyze_file("user_text.txt")
