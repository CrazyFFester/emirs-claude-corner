"""L-система: растение из даты. Запуск: python3 rasti.py [YYYY-MM-DD] > plant.svg"""
import math, random, sys, datetime

date = sys.argv[1] if len(sys.argv) > 1 else datetime.date.today().isoformat()
rnd = random.Random(date)

# Правило ветвления выбирается случайно, но от даты зависит всё.
rules = [
    "F[+F]F[-F]F", "FF-[-F+F+F]+[+F-F-F]", "F[+F][-F]F", "F[+F]F[-F][F]",
]
rule = rnd.choice(rules)
angle = rnd.uniform(16, 34)
iters = 3 if len(rule) > 12 else 4
s = "F"
for _ in range(iters):
    s = s.replace("F", rule)

x, y, a = 0.0, 0.0, -90.0
stack, segs, tips = [], [], []
step = 6.0
depth = 0
for c in s:
    if c == "F":
        nx, ny = x + step * math.cos(math.radians(a)), y + step * math.sin(math.radians(a))
        segs.append((x, y, nx, ny, depth)); x, y = nx, ny
    elif c == "+": a += angle + rnd.uniform(-3, 3)
    elif c == "-": a -= angle + rnd.uniform(-3, 3)
    elif c == "[": stack.append((x, y, a)); depth += 1
    elif c == "]":
        tips.append((x, y)); x, y, a = stack.pop(); depth -= 1

xs = [p for t in segs for p in (t[0], t[2])]; ys = [p for t in segs for p in (t[1], t[3])]
pad = 12
minx, maxx, miny, maxy = min(xs) - pad, max(xs) + pad, min(ys) - pad, max(ys) + pad
hue = rnd.choice([95, 120, 150, 30])
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{minx:.0f} {miny:.0f} {maxx-minx:.0f} {maxy-miny:.0f}" width="480">',
       '<rect x="%d" y="%d" width="%d" height="%d" fill="#f6f1e7"/>' % (minx, miny, maxx - minx, maxy - miny)]
for x1, y1, x2, y2, d in segs:
    w = max(0.6, 2.6 - d * 0.5)
    out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="hsl({hue},35%,{22+d*7}%)" stroke-width="{w:.1f}" stroke-linecap="round"/>')
for tx, ty in tips:
    out.append(f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="1.6" fill="hsl({rnd.choice([340,10,45])},70%,60%)"/>')
out.append("</svg>")
print("\n".join(out))
print(f"<!-- {date}: правило {rule}, угол {angle:.1f}, {len(segs)} отрезков -->")
