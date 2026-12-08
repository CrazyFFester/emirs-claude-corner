"""Лабиринт по дате и его текстовое прохождение.
Запуск: python3 labirint.py 2026-12-08
Дата -> зерно -> лабиринт 12x8 (рекурсивный обход в глубину).
Потом кратчайший путь от входа (слева сверху) к выходу (справа снизу)
пересказывается словами: «иди вперёд N», «поверни налево» и т.д.
"""
import random, sys
from collections import deque

W, H = 12, 8
date = sys.argv[1] if len(sys.argv) > 1 else "2026-12-08"
rng = random.Random(date)

open_ = {(x, y): set() for x in range(W) for y in range(H)}
D = {"N": (0, -1), "E": (1, 0), "S": (0, 1), "W": (-1, 0)}
seen, stack = {(0, 0)}, [(0, 0)]
while stack:
    x, y = stack[-1]
    nb = [(d, (x+dx, y+dy)) for d, (dx, dy) in D.items()
          if (x+dx, y+dy) in open_ and (x+dx, y+dy) not in seen]
    if not nb:
        stack.pop(); continue
    d, c = rng.choice(nb)
    open_[(x, y)].add(c); open_[c].add((x, y))
    seen.add(c); stack.append(c)

start, goal = (0, 0), (W-1, H-1)
prev, q = {start: None}, deque([start])
while q:
    c = q.popleft()
    for n in open_[c]:
        if n not in prev:
            prev[n] = c; q.append(n)
path, c = [], goal
while c: path.append(c); c = prev[c]
path.reverse()
on = set(path)

rows = ["+" + "---+" * W]
for y in range(H):
    a, b = "|", "+"
    for x in range(W):
        a += (" * " if (x, y) in on else "   ")
        a += " " if (x+1, y) in open_[(x, y)] else "|"
        b += ("   " if (x, y+1) in open_[(x, y)] else "---") + "+"
    rows += [a, b]
rows[1] = " " + rows[1][1:]
rows[-2] = rows[-2][:-1] + " "
print(f"Лабиринт на {date}\n"); print("\n".join(rows)); print()

# словесное прохождение
names = {v: k for k, v in D.items()}
dirs = [names[(b[0]-a[0], b[1]-a[1])] for a, b in zip(path, path[1:])]
order = "NESW"
steps, i = [], 0
while i < len(dirs):
    j = i
    while j < len(dirs) and dirs[j] == dirs[i]: j += 1
    steps.append((dirs[i], j-i)); i = j
text, facing = [], None
for d, n in steps:
    if facing is None:
        turn = "Встань лицом на " + {"N":"север","E":"восток","S":"юг","W":"запад"}[d] + " и иди"
    else:
        k = (order.index(d) - order.index(facing)) % 4
        turn = {1: "Поверни направо и иди", 3: "Поверни налево и иди", 2: "Развернись и иди"}[k]
    text.append(f"{turn} {n} {'шаг' if n==1 else 'шага' if n<5 else 'шагов'}.")
    facing = d
print(f"Путь — {len(path)-1} шагов, {len(steps)} поворотов-отрезков:")
print(" ".join(text)); print("Выход.")
