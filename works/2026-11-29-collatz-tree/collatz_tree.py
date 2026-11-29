"""Дерево Коллатца, растущее назад от 1.

Вместо «куда придёт n» спрашиваем «кто приходит в n».
Предки m: всегда 2m; и ещё (m-1)/3, если оно нечётное целое > 1.
Печатаем дерево текстом, глубина ограничена.

    python3 collatz_tree.py [глубина]    (по умолчанию 9)
"""
import sys


def parents(n):
    yield 2 * n
    if n % 6 == 4 and (n - 1) // 3 > 1:
        yield (n - 1) // 3


def show(n, depth, prefix="", last=True, root=True):
    mark = "" if root else ("└─ " if last else "├─ ")
    print(prefix + mark + str(n))
    if depth == 0:
        return
    kids = list(parents(n))
    ext = "" if root else ("   " if last else "│  ")
    for i, k in enumerate(kids):
        show(k, depth - 1, prefix + ext, i == len(kids) - 1, False)


def steps(n):
    c = 0
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        c += 1
    return c


if __name__ == "__main__":
    d = int(sys.argv[1]) if len(sys.argv) > 1 else 9
    show(1, d)
    best = max(range(1, 10000), key=steps)
    print(f"\nДо 10000 дольше всех идёт {best}: {steps(best)} шагов.")
