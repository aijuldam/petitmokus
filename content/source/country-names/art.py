# Flags and national symbols as small inline SVGs, drawn for the country baby-name articles.
import math


def _svg(inner, vb="0 0 300 200", extra=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" preserveAspectRatio="xMidYMid slice" {extra}>{inner}</svg>'


def _v3(a, b, c):
    return _svg(f'<rect width="100" height="200" fill="{a}"/><rect x="100" width="100" height="200" fill="{b}"/><rect x="200" width="100" height="200" fill="{c}"/>')


def _h3(a, b, c):
    return _svg(f'<rect width="300" height="67" fill="{a}"/><rect y="66.6" width="300" height="67" fill="{b}"/><rect y="133.3" width="300" height="67" fill="{c}"/>')


def _cross(bg, outer, inner=None):
    s = f'<rect width="300" height="200" fill="{bg}"/><rect x="84" width="48" height="200" fill="{outer}"/><rect y="76" width="300" height="48" fill="{outer}"/>'
    if inner:
        s += f'<rect x="96" width="24" height="200" fill="{inner}"/><rect y="88" width="300" height="24" fill="{inner}"/>'
    return _svg(s)


def _star(cx, cy, r, fill, n=5, inner=0.4, rot=-90, stroke=""):
    pts = []
    for i in range(n * 2):
        rr = r if i % 2 == 0 else r * inner
        a = math.radians(rot + i * 180 / n)
        pts.append(f"{cx + rr * math.cos(a):.2f},{cy + rr * math.sin(a):.2f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}" {stroke}/>'


def _us():
    s = '<rect width="300" height="200" fill="#fff"/>'
    h = 200 / 13
    for i in range(0, 13, 2):
        s += f'<rect y="{i * h:.2f}" width="300" height="{h:.2f}" fill="#B22234"/>'
    cw, ch = 132, 7 * h
    s += f'<rect width="{cw}" height="{ch:.2f}" fill="#3C3B6E"/>'
    for row in range(9):
        n = 6 if row % 2 == 0 else 5
        off = 11 if row % 2 == 0 else 22
        for k in range(n):
            s += _star(off + k * 22, 10.5 + row * (ch - 21) / 8, 5.2, "#fff")
    return _svg(s)


def _gb():
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 30" preserveAspectRatio="xMidYMid slice">'
            '<clipPath id="ujt"><path d="M30,15 h30 v15 z v15 h-30 z h-30 v-15 z v-15 h30 z"/></clipPath>'
            '<path d="M0,0 v30 h60 v-30 z" fill="#012169"/><path d="M0,0 L60,30 M60,0 L0,30" stroke="#fff" stroke-width="6"/>'
            '<path d="M0,0 L60,30 M60,0 L0,30" clip-path="url(#ujt)" stroke="#C8102E" stroke-width="4"/>'
            '<path d="M30,0 v30 M0,15 h60" stroke="#fff" stroke-width="10"/><path d="M30,0 v30 M0,15 h60" stroke="#C8102E" stroke-width="6"/></svg>')


def _si():
    s = '<rect width="300" height="67" fill="#fff"/><rect y="66.6" width="300" height="67" fill="#0057B8"/><rect y="133.3" width="300" height="67" fill="#ED1C24"/>'
    # simplified coat of arms: shield with Triglav and three stars
    s += '<path d="M48,30 h50 v38 c0,22 -25,32 -25,32 c0,0 -25,-10 -25,-32 z" fill="#0057B8" stroke="#ED1C24" stroke-width="4"/>'
    s += '<path d="M52,82 l12,-18 l9,-16 l9,16 l12,18 c-6,8 -21,14 -21,14 c0,0 -15,-6 -21,-14 z" fill="#fff"/>'
    for x, y in ((63, 44), (73, 38), (83, 44)):
        s += _star(x, y, 4.2, "#FFD500", n=6, inner=0.5)
    return _svg(s)


FLAGS = {
    "fr": lambda: _v3("#0055A4", "#fff", "#EF4135"),
    "ie": lambda: _v3("#169B62", "#fff", "#FF883E"),
    "it": lambda: _v3("#009246", "#fff", "#CE2B37"),
    "be": lambda: _v3("#111", "#FAE042", "#ED2939"),
    "de": lambda: _h3("#111", "#DD0000", "#FFCE00"),
    "nl": lambda: _h3("#AE1C28", "#fff", "#21468B"),
    "hu": lambda: _h3("#CE2939", "#fff", "#477050"),
    "at": lambda: _h3("#ED2939", "#fff", "#ED2939"),
    "es": lambda: _svg('<rect width="300" height="200" fill="#AA151B"/><rect y="50" width="300" height="100" fill="#F1BF00"/>'),
    "dk": lambda: _cross("#C8102E", "#fff"),
    "se": lambda: _cross("#006AA7", "#FECC00"),
    "is": lambda: _cross("#02529C", "#fff", "#DC1E35"),
    "cz": lambda: _svg('<rect width="300" height="100" fill="#fff"/><rect y="100" width="300" height="100" fill="#D7141A"/><path d="M0,0 L150,100 L0,200 z" fill="#11457E"/>'),
    "si": _si, "us": _us, "gb": _gb,
}

GREEN, DARK = "#2E8B57", "#1F6B41"


def _sym(inner):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">{inner}</svg>'


def _petals(n, d, fill, cx=50, cy=50, rot=0, stroke=""):
    return "".join(f'<path d="{d}" fill="{fill}" {stroke} transform="rotate({rot + i * 360 / n} {cx} {cy})"/>' for i in range(n))


def shamrock():
    heart = "M50,52 L29,31 A14.5,14.5 0 1 1 50,13 A14.5,14.5 0 1 1 71,31 Z"
    s = f'<path d="M50,52 C52,68 58,80 68,90" fill="none" stroke="{DARK}" stroke-width="5" stroke-linecap="round"/>'
    for r in (0, 112, -112):
        s += f'<path d="{heart}" fill="{GREEN}" transform="rotate({r} 50 52)"/>'
    for r in (0, 112, -112):
        s += f'<path d="M50,50 L50,26" stroke="{DARK}" stroke-width="2" stroke-linecap="round" opacity=".55" transform="rotate({r} 50 52)"/>'
    return _sym(f'<g transform="translate(0,-4)">{s}</g>')


def tulip(col, dark):
    s = f'<path d="M50,58 L50,94" stroke="{DARK}" stroke-width="5" stroke-linecap="round"/>'
    s += f'<path d="M50,90 C34,88 26,74 26,62 C38,66 48,76 50,90 Z" fill="{GREEN}"/><path d="M50,90 C66,88 74,74 74,62 C62,66 52,76 50,90 Z" fill="{DARK}"/>'
    s += f'<path d="M28,14 C36,20 40,24 42,30 L50,12 L58,30 C60,24 64,20 72,14 C76,36 70,60 50,60 C30,60 24,36 28,14 Z" fill="{col}"/>'
    s += f'<path d="M50,12 L58,30 C56,42 54,52 50,60 C46,52 44,42 42,30 Z" fill="{dark}"/>'
    return _sym(s)


def daisy(n=14, petal="#fff", centre="#F5B800", edge="#D9D2C5", pointed=False, leaf=True):
    d = "M50,50 C44,38 45,20 50,10 C55,20 56,38 50,50 Z" if pointed else "M50,50 C42,40 42,18 50,10 C58,18 58,40 50,50 Z"
    s = ""
    if leaf:
        s += f'<path d="M50,56 L50,96" stroke="{DARK}" stroke-width="4" stroke-linecap="round"/><path d="M50,88 C38,86 32,78 32,70 C42,72 49,78 50,88 Z" fill="{GREEN}"/>'
    s += _petals(n, d, petal, stroke=f'stroke="{edge}" stroke-width="1.2"')
    s += f'<circle cx="50" cy="50" r="11" fill="{centre}"/><circle cx="47" cy="47" r="3" fill="#fff" opacity=".45"/>'
    return _sym(s)


def edelweiss():
    d = "M50,50 C40,40 44,20 50,8 C56,20 60,40 50,50 Z"
    s = _petals(8, d, "#F4F1E6", stroke='stroke="#C9C3AE" stroke-width="1.2"')
    s += _petals(8, "M50,50 C45,42 47,30 50,24 C53,30 55,42 50,50 Z", "#fff", rot=22.5, stroke='stroke="#D9D2C5" stroke-width="1"')
    for i in range(6):
        a = math.radians(i * 60)
        s += f'<circle cx="{50 + 7 * math.cos(a):.1f}" cy="{50 + 7 * math.sin(a):.1f}" r="4.2" fill="#E9B800"/>'
    s += '<circle cx="50" cy="50" r="4.5" fill="#F7D34A"/>'
    return _sym(s)


def poppy():
    s = f'<path d="M50,56 C48,72 52,84 46,96" fill="none" stroke="{DARK}" stroke-width="4" stroke-linecap="round"/>'
    for cx, cy, c in ((36, 38, "#D62828"), (64, 38, "#E63946"), (38, 58, "#E63946"), (62, 58, "#D62828")):
        s += f'<circle cx="{cx}" cy="{cy}" r="21" fill="{c}"/>'
    s += '<circle cx="50" cy="48" r="9" fill="#2B2B2B"/><circle cx="50" cy="48" r="3.5" fill="#6B8F3A"/>'
    return _sym(s)


def linden():
    s = f'<path d="M50,84 C50,90 54,94 60,97" fill="none" stroke="{DARK}" stroke-width="4.5" stroke-linecap="round"/>'
    s += f'<path d="M50,88 C22,72 12,48 20,30 C26,16 42,14 50,26 C58,14 74,16 80,30 C88,48 78,72 50,88 Z" fill="{GREEN}"/>'
    s += f'<path d="M50,30 L50,84 M50,46 L34,36 M50,46 L66,36 M50,60 L32,52 M50,60 L68,52" stroke="{DARK}" stroke-width="2" stroke-linecap="round" fill="none" opacity=".6"/>'
    return _sym(s)


def oak():
    s = f'<path d="M50,96 L50,18" stroke="#5E4B2B" stroke-width="3" stroke-linecap="round"/>'
    lobes = [(50, 16, 10), (38, 30, 11), (62, 30, 11), (34, 48, 12), (66, 48, 12), (38, 66, 11), (62, 66, 11), (50, 76, 10), (50, 45, 14), (50, 62, 13), (50, 28, 10)]
    body = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#4F8A3C"/>' for x, y, r in lobes)
    veins = '<path d="M50,84 L50,18 M50,34 L40,28 M50,34 L60,28 M50,52 L36,46 M50,52 L64,46 M50,70 L40,64 M50,70 L60,64" stroke="#2F5E25" stroke-width="2" stroke-linecap="round" fill="none"/>'
    acorn = '<ellipse cx="76" cy="84" rx="8" ry="10" fill="#B07A3B"/><path d="M67,80 a9,7 0 0 1 18,0 z" fill="#7A5226"/>'
    return _sym(body + veins + acorn)


def carnation():
    s = f'<path d="M50,60 L50,96" stroke="{DARK}" stroke-width="4" stroke-linecap="round"/><path d="M50,84 C62,82 68,74 70,66 C60,68 52,74 50,84 Z" fill="{GREEN}"/>'
    for r, n, c in ((30, 16, "#C1121F"), (22, 12, "#E63946"), (13, 9, "#C1121F")):
        for i in range(n):
            a = math.radians(i * 360 / n + r)
            s += f'<circle cx="{50 + r * math.cos(a):.1f}" cy="{42 + r * math.sin(a):.1f}" r="{r * 0.3 + 2:.1f}" fill="{c}"/>'
        s += f'<circle cx="50" cy="42" r="{r}" fill="{c}"/>'
    s += '<circle cx="50" cy="42" r="5" fill="#E63946"/>'
    return _sym(s)


def rose():
    out = _petals(5, "M50,50 C30,44 28,20 50,12 C72,20 70,44 50,50 Z", "#C8102E", stroke='stroke="#8E0B20" stroke-width="1.2"')
    leaves = _petals(5, "M50,50 L46,8 L50,2 L54,8 Z", GREEN, rot=36)
    inner = _petals(5, "M50,50 C39,46 38,32 50,27 C62,32 61,46 50,50 Z", "#fff", rot=36, stroke='stroke="#D9D2C5" stroke-width="1"')
    return _sym(leaves + out + inner + '<circle cx="50" cy="50" r="7" fill="#F5B800"/>')


def cockade():
    return _sym('<circle cx="50" cy="50" r="42" fill="#EF4135"/><circle cx="50" cy="50" r="28" fill="#fff"/><circle cx="50" cy="50" r="14" fill="#0055A4"/>')


def stella():
    return _sym(_star(50, 53, 46, "#CE2B37") + _star(50, 53, 31, "#fff"))


def crowns():
    def crown(x, y, s):
        return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-14,10 L-16,-6 L-8,2 L0,-12 L8,2 L16,-6 L14,10 Z" fill="#FECC00" stroke="#C99700" stroke-width="1.2" stroke-linejoin="round"/>'
                '<circle cx="-16" cy="-7" r="2.6" fill="#FECC00"/><circle cx="0" cy="-13" r="2.6" fill="#FECC00"/><circle cx="16" cy="-7" r="2.6" fill="#FECC00"/><rect x="-14" y="10" width="28" height="4" rx="1.5" fill="#C99700"/></g>')
    return _sym('<circle cx="50" cy="50" r="46" fill="#006AA7"/>' + crown(32, 36, 1.05) + crown(68, 36, 1.05) + crown(50, 68, 1.05))


def triglav():
    return _sym('<circle cx="50" cy="50" r="46" fill="#0057B8"/><path d="M12,74 L32,46 L42,58 L50,26 L58,58 L68,46 L88,74 C78,88 64,96 50,96 C36,96 22,88 12,74 Z" fill="#fff"/>'
                '<path d="M20,80 q7.5,-6 15,0 t15,0 t15,0 t15,0" fill="none" stroke="#0057B8" stroke-width="3"/>' + "".join(_star(x, y, 5, "#FFD500", n=6, inner=0.5) for x, y in ((36, 20), (50, 13), (64, 20))))


def us_star():
    return _sym('<circle cx="50" cy="50" r="46" fill="#3C3B6E"/>' + _star(50, 40, 17, "#fff") + _star(29, 66, 11, "#fff") + _star(71, 66, 11, "#fff"))


# country -> (drawing, name of the symbol in English)
SYMBOLS = {
    "ie": (shamrock, "shamrock"), "nl": (lambda: tulip("#F77F00", "#D95F02"), "tulip"), "hu": (lambda: tulip("#CE2939", "#A31F2D"), "tulip"),
    "at": (edelweiss, "edelweiss"), "be": (poppy, "poppy"), "cz": (linden, "linden leaf"), "de": (oak, "oak leaf"),
    "dk": (lambda: daisy(16), "marguerite daisy"), "is": (lambda: daisy(8, leaf=False), "mountain avens"), "es": (carnation, "carnation"),
    "gb": (rose, "Tudor rose"), "fr": (cockade, "tricolour cockade"), "it": (stella, "Stella d'Italia"), "se": (crowns, "three crowns"),
    "si": (triglav, "Mount Triglav"), "us": (us_star, "stars"),
}
