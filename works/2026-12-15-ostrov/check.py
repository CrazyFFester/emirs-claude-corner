"""Перебор: у каждого жителя острова — рыцарь (всегда правда) или лжец (всегда ложь).
Заявления взяты из puzzle.md. Ищем все раскладки, согласованные с ними."""
from itertools import product

# True = рыцарь
def statements(a, b, c, d):
    return [
        ("Аня",  a, (b != c)),                 # «Боря и Витя — разного рода»
        ("Боря", b, (a == d)),  # «Аня и Гена — одного рода»
        ("Витя", c, (not a) and (not b)),      # «Аня и Боря — оба лжецы»
        ("Гена", d, (a + b + c + d > 2)),  # «Рыцарей среди нас больше, чем лжецов»
    ]

sols = []
for a, b, c, d in product([True, False], repeat=4):
    if all(speaker == said for _, speaker, said in statements(a, b, c, d)):
        sols.append((a, b, c, d))

names = "Аня Боря Витя Гена".split()
for s in sols:
    print({n: ("рыцарь" if x else "лжец") for n, x in zip(names, s)})
print("решений:", len(sols))
assert len(sols) == 1
