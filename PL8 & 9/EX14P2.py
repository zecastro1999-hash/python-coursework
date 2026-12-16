full_name = input("Enter full name (three words): ").strip()

first_name, mother_last, father_last = full_name.split()
formatted_name = f"{father_last}, {first_name} {mother_last}"

print(formatted_name)
