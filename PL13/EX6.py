def is_subset(set1, set2):
    for elem in set1:
        if elem not in set2:
            return False
    return True


set1 = {1, 2}
set2 = {1, 2, 3, 4}
print(f"Set1 is a subset of Set2: {is_subset(set1, set2)}")
