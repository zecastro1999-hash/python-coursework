# PL7 - Exercicio 8
# Rastreio (trace) das variaveis n e s ate ao fim da execucao:
#   1.a chamada: recurse(3, 0) -> n != 0 -> chama recurse(2, 3)   [n=3, s=0 -> n-1=2, n+s=3]
#   2.a chamada: recurse(2, 3) -> n != 0 -> chama recurse(1, 5)   [n=2, s=3 -> n-1=1, n+s=5]
#   3.a chamada: recurse(1, 5) -> n != 0 -> chama recurse(0, 6)   [n=1, s=5 -> n-1=0, n+s=6]
#   4.a chamada: recurse(0, 6) -> n == 0 -> print(6) e termina.
# Output final: 6


def recurse(n, s):
    print(f"Trace -> n = {n}, s = {s}")
    if n == 0:
        print("Output:", s)
    else:
        recurse(n - 1, n + s)


recurse(3, 0)
