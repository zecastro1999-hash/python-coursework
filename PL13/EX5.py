def sort_dicts_by_key(dict_list, key):
    result = dict_list[:]
    n = len(result)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if result[j][key] < result[min_idx][key]:
                min_idx = j
        result[i], result[min_idx] = result[min_idx], result[i]
    return result


students = [
    {"name": "Alice", "age": 25},
    {"name": "Bob", "age": 22},
    {"name": "Charlie", "age": 23},
]

sorted_students = sort_dicts_by_key(students, "age")
print("Sorted by age:")
print(sorted_students)
