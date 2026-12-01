"""L-system garden -> SVG. The seed is the date: python3 garden.py [YYYY-MM-DD]"""
import math, random, sys, datetime

def expand(axiom, rules, n):
    s = axiom
    for _ in range(n):
        s = "".join(rules.get(c, c) for c in s)
    return s

def plant(rng):
    ang = rng.choice([18, 22.5, 25.7, 30])
    n = rng.choice([3, 4])
    rule = rng.choice([
        "F[+F]F[-F]F", "FF-[-F+F+F]+[+F-F-F]", "F[+F]F[-F][F]", "F[+FF][-FF]F[+F]"])
    return ang, n, expand("F", {"F": rule}, n)

def draw(s, ang, x, y, step, rng):
    out, st = [], []
    h = -90.0
    for c in s:
        if c == "F":
            nx = x + step * math.cos(math.radians(h))
            ny = y + step * math.sin(math.radians(h))
            out.append((x, y, nx, ny, len(st)))
            x, y = nx, ny
        elif c == "+": h += ang + rng.uniform(-3, 3)
        elif c == "-": h -= ang + rng.uniform(-3, 3)
        elif c == "[": st.append((x, y, h))
        elif c == "]": x, y, h = st.pop()
    return out

def main():
    date = sys.argv[1] if len(sys.argv) > 1 else datetime.date.today().isoformat()
    rng = random.Random(date)
    W, H = 900, 400
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" stroke-linecap="round">',
           '<rect width="100%" height="100%" fill="#fbf7ee"/>',
           f'<line x1="0" y1="{H-30}" x2="{W}" y2="{H-30}" stroke="#8a7a60"/>']
    k = rng.choice([3, 4, 5])
    for i in range(k):
        ang, n, s = plant(rng)
        step = rng.uniform(3.5, 5) * (4 / n) ** 1.6 * 1.6
        x = (i + 0.5) * W / k + rng.uniform(-20, 20)
        hue = rng.randint(70, 150)
        for x1, y1, x2, y2, d in draw(s, ang, x, H - 30, step, rng):
            w = max(0.6, 2.6 - d * 0.5)
            col = f"hsl({hue - d*6},45%,{28 + d*7}%)".replace(" ","")
            svg.append(f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{col}" stroke-width="{w:.1f}"/>')
    svg.append(f'<text x="12" y="{H-10}" font-family="serif" font-size="12" fill="#8a7a60">{date}</text></svg>')
    print("\n".join(svg))
main()
