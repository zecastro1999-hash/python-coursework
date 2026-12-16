def is_sorted(lst):
    contador=0
    for i in range(1, len(lst)):
        if lst[i-1] != lst[i]-1:
            return False
    return True
