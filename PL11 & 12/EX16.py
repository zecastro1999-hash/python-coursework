def top_students(students):
    if len(students) == 0:
        return []

    highest_score = students[0][1]
    for i in range(1, len(students)):
        if students[i][1] > highest_score:
            highest_score = students[i][1]

    best_names = []
    for name, score in students:
        if score == highest_score:
            best_names.append(name)
    return best_names


students = [("Alice", 92), ("Bob", 85), ("Charlie", 92)]
print(top_students(students))  # Output: ['Alice', 'Charlie']
