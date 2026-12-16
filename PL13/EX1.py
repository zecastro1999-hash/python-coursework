numbers = [1, 2, 2, 3, 3, 3, 4]

counts = {}
for num in numbers:
    if num in counts:
        counts[num] += 1
    else:
        counts[num] = 1

print(counts)  # Output: {1: 1, 2: 2, 3: 3, 4: 1}
