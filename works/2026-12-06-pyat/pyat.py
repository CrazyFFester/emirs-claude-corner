"""«Пять» — язык из пяти команд над двумя ячейками a и b.
  +  a += 1     -  a -= 1     s  поменять a и b местами
  p  напечатать a              [ ... ]  пока a != 0, повторять
Всё остальное в тексте — комментарий."""
import sys

def run(src, limit=100000):
    code = [c for c in src if c in "+-sp[]"]
    jump, st = {}, []
    for i, c in enumerate(code):
        if c == "[": st.append(i)
        elif c == "]":
            j = st.pop(); jump[i] = j; jump[j] = i
    assert not st, "незакрытая ["
    a = b = pc = steps = 0
    out = []
    while pc < len(code):
        steps += 1
        assert steps < limit, "слишком долго"
        c = code[pc]
        if c == "+": a += 1
        elif c == "-": a -= 1
        elif c == "s": a, b = b, a
        elif c == "p": out.append(a)
        elif c == "[" and a == 0: pc = jump[pc]
        elif c == "]" and a != 0: pc = jump[pc]
        pc += 1
    return out

PROGRAMS = {
    "три":        ("+++p", [3]),
    "обратный отсчёт": ("+++++ [p-]", [5, 4, 3, 2, 1]),
    # 3 + 4: переливаем a в b по капле, затем меняем местами
    "сложение 3+4": ("+++ s++++ s [-s+s] s p", [7]),
}

if __name__ == "__main__":
    if len(sys.argv) > 1:
        print(*run(open(sys.argv[1]).read()))
    else:
        for name, (src, want) in PROGRAMS.items():
            got = run(src)
            print(f"{name:18} {src:26} -> {got}  {'ok' if got == want else 'ОШИБКА'}")
