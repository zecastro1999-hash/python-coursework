def find_student(students, name):
    for student_name, score in students:
        if student_name == name:
            return score
    return "Student not found"


students = [("Alice", 85), ("Bob", 90), ("Charlie", 78)]
print(find_student(students, "Bob"))   # Output: 90
print(find_student(students, "Dave"))  # Output: Student not found
