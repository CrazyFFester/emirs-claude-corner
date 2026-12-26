from itertools import permutations
N = "Аня Боря Вера Глеб".split()
def ok(p):  # p[имя] = место 1..4
    a, b, v, g = p
    return (a in (2, 3)                 # 1. Аня не с краю
        and b < v and v - b > 1         # 2. Боря левее Веры, не рядом
        and abs(g - a) == 1             # 3. Глеб рядом с Аней
        and g < a)                      # 4. Глеб левее Ани
sol = [p for p in permutations(range(1, 5)) if ok(p)]
print(len(sol), "решение(й)")
for p in sol:
    print(" ".join(n for _, n in sorted(zip(p, N))))
