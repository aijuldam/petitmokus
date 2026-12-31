# Draws one share image (1200x630 PNG) per country article and language: flag, national symbol, the two number-one names.
#   python3 gen_art.py <names.json> <site folder> [lang,country ...]
import base64, html, os, subprocess, sys, tempfile
import gen_countries as gc
import art

SITE = sys.argv[2]
OUT = os.path.join(SITE, "public", "journal", "names")
FONTS = os.path.join(SITE, "..", "..", "node_modules", ".pnpm", "@fontsource-variable+nunito@5.3.0", "node_modules", "@fontsource-variable", "nunito", "files")
LABEL = {"en": ("Most popular baby names", "Girls", "Boys"), "fr": ("Prénoms les plus donnés", "Filles", "Garçons"), "hu": ("Legnépszerűbb babanevek", "Lányok", "Fiúk"),
         "de": ("Beliebteste Vornamen", "Mädchen", "Jungen"), "it": ("Nomi più diffusi", "Femmine", "Maschi"), "es": ("Nombres más populares", "Niñas", "Niños"), "pt": ("Nomes mais populares", "Meninas", "Meninos")}


def b64(path):
    return base64.b64encode(open(path, "rb").read()).decode()


FONT_CSS = "".join(f"@font-face{{font-family:Nunito;font-weight:200 1000;src:url(data:font/woff2;base64,{b64(os.path.join(FONTS, f))}) format('woff2');unicode-range:{r}}}"
                   for f, r in (("nunito-latin-wght-normal.woff2", "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122"),
                                ("nunito-latin-ext-wght-normal.woff2", "U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0")))
LOGO = b64(os.path.join(SITE, "public", "brand", "petitmokus-logo-color.svg"))


def page(lang, c):
    name = gc.cap(gc.C[lang][c][0])
    y = gc.DATA[c]["girls"]["year"]
    g, b = gc.TOP[c]["girls"][0], gc.TOP[c]["boys"][0]
    head, gl, bl = LABEL[lang]
    size = 84 if len(name) <= 11 else 68 if len(name) <= 16 else 54 if len(name) <= 22 else 46
    e = html.escape
    row = lambda cls, lab, r: f'<div class="row {cls}"><span class="lab">{e(lab)}</span><span class="nm">{e(r[1])}</span><span class="ct">{e(gc.val(r[2], lang))}</span></div>'
    return f"""<!doctype html><meta charset="utf-8"><style>{FONT_CSS}
*{{box-sizing:border-box;margin:0}}body{{width:1200px;height:630px;overflow:hidden;background:#f9f6f1;font-family:Nunito,sans-serif;color:#5c4a3d;position:relative}}
.blob{{position:absolute;border-radius:50%}}.b1{{width:560px;height:560px;left:-150px;top:-170px;background:#fcefe2}}.b2{{width:420px;height:420px;right:-120px;bottom:-190px;background:#e1efe7}}
.art{{position:absolute;left:70px;top:118px;width:430px;height:380px}}
.flag{{position:absolute;left:0;top:20px;width:390px;height:260px;border-radius:26px;overflow:hidden;transform:rotate(-5deg);box-shadow:0 18px 40px rgb(153 123 102/.28);border:6px solid #fff}}.flag svg{{width:100%;height:100%;display:block}}
.sym{{position:absolute;right:0;bottom:0;width:200px;height:200px;border-radius:50%;background:#fdfdfc;box-shadow:0 12px 30px rgb(153 123 102/.25);padding:26px;border:1px solid #eae2d7}}.sym svg{{width:100%;height:100%;display:block}}
.txt{{position:absolute;left:560px;top:74px;width:580px}}
.eyebrow{{font-size:27px;font-weight:800;color:#b1435f;letter-spacing:.2px}}
h1{{font-size:{size}px;line-height:1.04;font-weight:900;margin-top:6px;letter-spacing:-1px}}
.year{{display:inline-block;margin-top:14px;padding:4px 20px;border-radius:99px;background:#5c4a3d;color:#fff;font-size:28px;font-weight:800}}
.rows{{margin-top:26px;display:grid;gap:14px}}
.row{{display:flex;align-items:baseline;gap:18px;padding:12px 26px 14px;border-radius:26px}}.g{{background:#f8e7eb;color:#7e3043}}.b{{background:#e4edf6;color:#2f5578}}
.lab{{font-size:23px;font-weight:800;width:118px;flex:none;opacity:.85}}.nm{{font-size:56px;font-weight:900;line-height:1.05;flex:1;white-space:nowrap}}.ct{{font-size:26px;font-weight:800;opacity:.8;white-space:nowrap}}
.foot{{position:absolute;left:70px;bottom:34px;display:flex;align-items:center;gap:12px;font-size:26px;font-weight:800}}.foot img{{width:46px;height:46px}}
</style><div class="blob b1"></div><div class="blob b2"></div>
<div class="art"><div class="flag">{art.FLAGS[c]()}</div><div class="sym">{art.SYMBOLS[c][0]()}</div></div>
<div class="txt"><div class="eyebrow">{e(head)}</div><h1>{e(name)}</h1><div class="year">{y}</div>
<div class="rows">{row("g", gl, g)}{row("b", bl, b)}</div></div>
<div class="foot"><img src="data:image/svg+xml;base64,{LOGO}" alt="">petitmokus.com</div>"""


def render(lang, c):
    from PIL import Image
    slug = gc.slug(lang, c)
    with tempfile.TemporaryDirectory() as d:
        h, raw = os.path.join(d, "p.html"), os.path.join(d, "p.png")
        open(h, "w", encoding="utf-8").write(page(lang, c))
        subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={d}/u", "--virtual-time-budget=3000",
                        f"--screenshot={raw}", "--window-size=1200,630", "file://" + h], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=90)
        im = Image.open(raw).convert("RGB").quantize(colors=160, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
        os.makedirs(OUT, exist_ok=True)
        dest = os.path.join(OUT, slug + ".png")
        im.save(dest, optimize=True)
    return dest


if __name__ == "__main__":
    todo = [a.split(",") for a in sys.argv[3:]] or [(l, c) for l in gc.LANGS for c in gc.ORDER]
    for lang, c in todo:
        d = render(lang, c)
        print(lang, c, os.path.getsize(d) // 1024, "KB")
