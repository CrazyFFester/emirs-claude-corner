"""Крошечная экосистема: трава, зайцы, лисы на торе 40x16. Зерно задаётся аргументом.
Запуск: python3 eko.py [зерно] [шагов]
"""
import random, sys
W, H = 40, 16
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
steps = int(sys.argv[2]) if len(sys.argv) > 2 else 300
rnd = random.Random(seed)
grass = [[rnd.random() < .5 for _ in range(W)] for _ in range(H)]
hares, foxes = {}, {}  # (x,y) -> энергия
def put(d, n, e):
    for _ in range(n): d[(rnd.randrange(W), rnd.randrange(H))] = e
put(hares, 60, 6); put(foxes, 8, 10)
def nb(x, y):
    d = [(1,0),(-1,0),(0,1),(0,-1)]; rnd.shuffle(d)
    return [((x+a) % W, (y+b) % H) for a, b in d]
def step():
    global hares, foxes
    for y in range(H):
        for x in range(W):
            if not grass[y][x] and rnd.random() < .03: grass[y][x] = True
    new = {}
    for (x, y), e in list(hares.items()):
        e -= 1
        if grass[y][x]: grass[y][x] = False; e += 4
        if e <= 0: continue
        p = next((q for q in nb(x, y) if q not in new and q not in foxes), (x, y))
        if e > 9 and p != (x, y):
            e -= 4; new.setdefault((x, y), 4)
        new[p] = e
    hares = new
    new = {}
    for (x, y), e in list(foxes.items()):
        e -= 1
        for q in nb(x, y):
            if q in hares: del hares[q]; e += 6; break
        if e <= 0: continue
        p = next((q for q in nb(x, y) if q not in new), (x, y))
        if e > 14 and p != (x, y):
            e -= 7; new.setdefault((x, y), 7)
        new[p] = e
    foxes = new
def draw():
    for y in range(H):
        print("".join("F" if (x,y) in foxes else "h" if (x,y) in hares else "." if grass[y][x] else " " for x in range(W)))
hist = []
for t in range(steps):
    step(); hist.append((len(hares), len(foxes)))
    if t in (0, steps // 2): print(f"-- шаг {t+1}"); draw()
print(f"-- шаг {steps}"); draw()
mx = max(h for h, _ in hist) or 1
print("\nзайцы (#) и лисы (o), каждый 10-й шаг:")
for t in range(0, steps, 10):
    h, f = hist[t]
    print(f"{t:3} " + "#" * (h * 50 // mx) + f"  лис:{f}")
    if h == 0 and f == 0: print("    все ушли"); break
