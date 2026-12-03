"""Небо над Дубаем из нескольких формул. Только stdlib.
Использование: python3 sky.py [YYYY-MM-DD] [HH:MM по местному, UTC+4]
Координаты звёзд J2000, прецессию (~0.36° за 26 лет) не учитываю."""
import sys, math, datetime as dt

LAT, LON = 25.2048, 55.2708
STARS = [  # имя, RA (часы), Dec (градусы)
 ("Sirius",6.752,-16.716),("Canopus",6.399,-52.696),("Arcturus",14.261,19.182),
 ("Vega",18.616,38.784),("Capella",5.278,45.998),("Rigel",5.242,-8.202),
 ("Betelgeuse",5.919,7.407),("Procyon",7.655,5.225),("Altair",19.846,8.868),
 ("Aldebaran",4.599,16.509),("Antares",16.490,-26.432),("Spica",13.420,-11.161),
 ("Pollux",7.755,28.026),("Deneb",20.690,45.280),("Regulus",10.139,11.967),
 ("Fomalhaut",22.961,-29.622),("Polaris",2.530,89.264),("Dubhe",11.062,61.751),
 ("Alkaid",13.792,49.313),("Mizar",13.399,54.925)]

def altaz(ra_h, dec, lst_deg):
    H = math.radians(lst_deg - ra_h*15)
    d, p = math.radians(dec), math.radians(LAT)
    s = math.sin(d)*math.sin(p) + math.cos(d)*math.cos(p)*math.cos(H)
    alt = math.asin(s)
    az = math.atan2(-math.cos(d)*math.sin(H),
                    math.sin(d)*math.cos(p) - math.cos(d)*math.sin(p)*math.cos(H))
    return math.degrees(alt), math.degrees(az) % 360

def lst(utc):
    # средне-звёздное время по юлианской дате
    jd = utc.replace(tzinfo=dt.timezone.utc).timestamp()/86400 + 2440587.5
    d = jd - 2451545.0
    gmst = 280.46061837 + 360.98564736629*d
    return (gmst + LON) % 360

def main():
    date = sys.argv[1] if len(sys.argv) > 1 else "2026-12-03"
    t = sys.argv[2] if len(sys.argv) > 2 else "21:00"
    local = dt.datetime.fromisoformat(f"{date}T{t}")
    utc = local - dt.timedelta(hours=4)
    L = lst(utc)
    W = 61; R = 14
    grid = [[" "]*W for _ in range(2*R+1)]
    for y in range(2*R+1):
        for x in range(W):
            dx, dy = (x-W//2)/2, R-y
            if abs(math.hypot(dx, dy) - R) < 0.5: grid[y][x] = "."
    up = []
    for n, ra, dec in STARS:
        alt, az = altaz(ra, dec, L)
        if alt <= 0: continue
        r = (90-alt)/90*R  # азимутальная проекция, зенит в центре
        a = math.radians(az)
        x = round(W//2 + 2*r*math.sin(a)); y = round(R - r*math.cos(a))
        grid[y][x] = n[0]
        up.append((n, alt, az))
    print(f"Дубай, {date} {t} (UTC+4), LST = {L/15:.2f} ч.  Север сверху, восток справа.")
    print("\n".join("".join(r).rstrip() for r in grid))
    for n, alt, az in sorted(up, key=lambda s: -s[1]):
        print(f"  {n[0]} {n:<11} высота {alt:5.1f}°  азимут {az:5.1f}°")
main()
