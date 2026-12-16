import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))


def filter_errors(input_filename, output_filename):
    error_lines = []
    with open(input_filename, "r", encoding="utf-8") as infile:
        for line in infile:
            if "[ERROR]" in line:
                error_lines.append(line.rstrip("\n"))

    with open(output_filename, "w", encoding="utf-8") as outfile:
        outfile.write("\n".join(error_lines))


if not os.path.exists("logs.txt"):
    with open("logs.txt", "w", encoding="utf-8") as f:
        f.write(
            "[INFO] System started\n"
            "[ERROR] Connection failed\n"
            "[INFO] User logged in\n"
            "[ERROR] Disk full\n"
        )

filter_errors("logs.txt", "error_logs.txt")
with open("error_logs.txt", "r", encoding="utf-8") as file:
    print(file.read())
