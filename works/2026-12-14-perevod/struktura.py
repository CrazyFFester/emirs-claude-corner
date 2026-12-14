"""Третий перевод: стихотворение как структура. Читает оба текста и печатает
строфы как столбики: строка = ряд, длина строки в словах = ширина.
Сравнивает русский и английский: где язык «сжимает» или «растягивает»."""
import pathlib
here = pathlib.Path(__file__).parent
def stanzas(p):
    t = p.read_text(encoding="utf-8").split("\n", 1)[1]
    return [[l for l in s.splitlines() if l.strip()] for s in t.strip().split("\n\n")]
ru = stanzas(here / ".." / "2026-12-10-zimnee" / "zimnee.md")
en = stanzas(here / "winter.md")
for i, (a, b) in enumerate(zip(ru, en), 1):
    print(f"строфа {i}: {len(a)} строк / {len(b)} lines")
    for x, y in zip(a, b):
        nx, ny = len(x.split()), len(y.split())
        print(f"  {'#'*nx:<10}|{'#'*ny:<10} {nx:>2} {ny:>2}")
tot = lambda s: sum(len(l.split()) for st in s for l in st)
print(f"слов: ru {tot(ru)}, en {tot(en)}")
