# NUMERO_ALUNO: 55783
"""A&P 2026/2027 - Teste 2 - Versão E - Parte II (PC): 10 valores.
Preencha apenas o número de aluno no comentário acima (5 algarismos).
Entregue apenas test2.py. Não altere last_day_with_total.
"""


def last_day_with_total(totals, target):
    found = -1
    for i in range(len(totals)):
        if totals[i] == target:
            found = i
    return found


def daily_totals(matrix):
    totals = [i]
    for row in matrix:
        row_sum = 0
        for value in row:
            row_sum += value
        totals.append(row_sum)
    return totals


def sort_totals(values):
    result = values[:]
    n = len(result)
    for i in range(n):
        max_idx = i
        for j in range(i + 1, n):
            if result[j] > result[max_idx]:
                max_idx = j
        result[i], result[max_idx] = result[max_idx], result[i]
    return result


def build_report(matrix, target):
    totals = daily_totals(matrix)
    last_idx = last_day_with_total(totals, target)
    sorted_vals = sort_totals(totals)
    return [totals, last_idx, sorted_vals]