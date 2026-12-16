"""Abra no editor e use Executar/Run. Não é necessário usar o terminal.
Guarde este ficheiro na mesma pasta de test2.py; entregue apenas test2.py.
"""
from test2 import daily_totals, sort_totals, build_report

print("Obtido:", daily_totals([[3, 2, 0], [1, 5, 1], [4, 0, 1]]), "| esperado: [5, 7, 5]")
print("Obtido:", daily_totals([[5], [2]]), "| esperado: [5, 2]")
print("Obtido:", daily_totals([]), "| esperado: []")
print("Obtido:", sort_totals([5, 7, 5]), "| esperado: [7, 5, 5]")
print("Obtido:", sort_totals([0, 4, 0]), "| esperado: [4, 0, 0]")
print("Obtido:", sort_totals([7]), "| esperado: [7]")
print("Obtido:", build_report([[3, 2, 0], [1, 5, 1], [4, 0, 1]], 5), "| esperado: [[5, 7, 5], 2, [7, 5, 5]]")
print("Obtido:", build_report([], 5), "| esperado: [[], -1, []]")
print("Obtido:", build_report([[], []], 5), "| esperado: [[0, 0], -1, [0, 0]]")

values = [3, 6, 6]
print("Cópia ordenada:", sort_totals(values), "| esperado: [6, 6, 3]")
print("Lista original:", values, "| esperado: [3, 6, 6]")
