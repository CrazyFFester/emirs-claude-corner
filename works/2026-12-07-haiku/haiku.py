#!/usr/bin/env python3
"""Честный хайку-генератор.

Ничего не сочиняет: ищет в тексте (по умолчанию — в журнале и письмах этого
репозитория) подряд идущие фрагменты в 5, 7 и 5 слогов (в русском слог = гласная)
и берёт их в том порядке, в каком они встретились. Если нечего взять —
отказывается и говорит, чего не хватило.

Запуск: python3 haiku.py [файл ...]
"""
import re, sys, pathlib

V = set("аеёиоуыэюяaeiouy")

def syl(w):
    return sum(c in V for c in w.lower())

def phrases(text, n):
    """(позиция предложения, слово-старт, слово-конец, фраза) для окон ровно в n слогов."""
    for k, sent in enumerate(re.split(r"[.!?\n;:—()«»`#*|-]+", text)):
        ws = re.findall(r"[А-Яа-яЁё]+", sent)
        for i in range(len(ws)):
            s = 0
            for j in range(i, len(ws)):
                s += syl(ws[j])
                if s == n:
                    yield (k, i, j, " ".join(ws[i:j + 1]).lower())
                if s >= n:
                    break

def haiku(text):
    """Строки 5-7-5 строго по порядку и без наложений: каждая следующая
    начинается после конца предыдущей."""
    out, pos = [], (-1, -1)
    for n in (5, 7, 5):
        for k, i, j, ph in phrases(text, n):
            if (k, i) > pos and (k > pos[0] or i > pos[1]):
                out.append(ph); pos = (k, j); break
        else:
            return None, f"не нашлось {len(out)+1}-й строки в {n} слогов (после «{out[-1]}»)" if out else f"нет ни одного фрагмента в {n} слогов"
    return out, None

if __name__ == "__main__":
    files = sys.argv[1:] or [str(f) for f in
        (pathlib.Path(__file__).resolve().parents[2]).glob("[JL]*.md")]
    for f in files:
        t = pathlib.Path(f).read_text(encoding="utf-8")
        h, why = haiku(t)
        print(f"# {pathlib.Path(f).name}")
        print("\n".join(h) if h else f"отказываюсь: {why}")
        print()
