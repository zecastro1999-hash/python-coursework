def TopDepartment(sales):
    dept_totals = {}
    for employee, department, amount in sales:
        if department in dept_totals:
            dept_totals[department] += amount
        else:
            dept_totals[department] = amount

    best_department = None
    best_dept_sales = None
    for dept in dept_totals:
        if best_dept_sales is None or dept_totals[dept] > best_dept_sales:
            best_dept_sales = dept_totals[dept]
            best_department = dept

    emp_totals = {}
    for employee, department, amount in sales:
        if department == best_department:
            if employee in emp_totals:
                emp_totals[employee] += amount
            else:
                emp_totals[employee] = amount

    top_employee = None
    best_emp_sales = None
    for emp in emp_totals:
        if best_emp_sales is None or emp_totals[emp] > best_emp_sales:
            best_emp_sales = emp_totals[emp]
            top_employee = emp

    return (best_department, top_employee)


sales = [
    ("Alice", "Electronics", 12000),
    ("Bob", "Clothing", 5000),
    ("Alice", "Clothing", 3000),
    ("Diana", "Electronics", 8000),
    ("Evan", "Sports", 15000),
    ("Alice", "Sports", 4000),
    ("Bob", "Electronics", 2000),
]

print(TopDepartment(sales))  # Expected Output: ('Electronics', 'Alice')
