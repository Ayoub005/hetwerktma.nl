"""Version A: the same website with real photos. All pictures: Unsplash licence (free, also commercial).
To use his own photo: put it in docs/assets/ and replace the id below by the file name, e.g. "team.jpg"."""
import re

import build as B
from content import *

PH = {  # name: (photo, focus point)
    "dawn": ("1655478157959-3fcfc543c1a2", "62% 60%"), "truck": ("1792354580379-862923063c24", "55% 70%"),
    "forklift": ("1620388640785-892616248ec8", "40% 50%"), "stock": ("1709803857195-dbd9eb6dc4bf", "50% 50%"), "hall": ("1586528116022-aeda1613c63d", "50% 60%"),
    "site": ("1504307651254-35680f356dfd", "50% 40%"), "crew": ("1541888946425-d81bb19240f5", "60% 80%"), "plan": ("1503387762-592deb58ef4e", "40% 50%"),
    "clean": ("1781637590564-01c65dbf2039", "62% 50%"), "glass": ("1795059405816-e3bdea965ab6", "50% 50%"),
    "guard": ("1680714246510-94d1055e4a8b", "14% 50%"), "door": ("1485230405346-71acb9518d9c", "16% 50%"), "tower": ("1724424362395-089675432137", "50% 50%"),
    "night": ("1611938845621-f7d331a14255", "50% 50%"), "office": ("1556761175-4b46a572b786", "50% 50%"),
}
SEC = {"transport": ["truck", "forklift", "stock"], "bouw": ["site", "crew", "plan"], "schoonmaak": ["clean", "glass"], "beveiliging": ["guard", "door", "tower"]}
PAGE = {"vacatures": "stock", "werkgevers": "crew", "werkzoekenden": "clean", "over-ons": "hall", "contact": "tower", "sectoren": "site", "404": "night"}


class Foto(B.Site):
    foto = True

    def src(s, n, w):
        f = PH[n][0]
        return f"{s.ab}assets/{f}" if "." in f else f"https://images.unsplash.com/photo-{f}?auto=format&amp;fit=max&amp;q=72&amp;w={w}"

    def img(s, n, alt="", sizes="100vw", eager=False):
        ss = ", ".join(f"{s.src(n, w)} {w}w" for w in (640, 1080, 1600, 2200))
        return f'<img src="{s.src(n, 1080)}" srcset="{ss}" sizes="{sizes}" alt="{alt}" style="object-position:{PH[n][1]}" {"fetchpriority=high" if eager else "loading=lazy"} decoding="async">'

    def crop(s, k): return s.img(SEC[k][0], "", "(max-width:900px) 92vw, 460px")

    def jobimg(s, i, k):
        n = sum(j[0] == k for j in JOBS[:i]); a = SEC[k]
        return s.src(a[n % len(a)], 800).replace("&amp;", "&"), PH[a[n % len(a)]][1]

    def head(s, h, p, sec, more="", drift=0):
        n = PAGE.get(s.slug) or SEC[sec][0]
        return f'<section class="ph"><div class="phi">{s.img(n, "", "100vw", True)}</div><div class="wrap pht"><h1 class="huge">{h}</h1><p class="lead">{p}</p>{more}</div></section>'

    def end(s):
        return super().end().replace('<section class="end-cta">', f'<section class="end-cta"><div class="ebg">{s.img("night")}</div>')

    def p_home(s):
        t = s.t
        fr = f'<article class="fr on"><div class="fi">{s.img("dawn", "", "100vw", True)}</div><div class="ft"><h1 class="mega"><span>{t("h1a")}</span> <span>{t("h1b")}</span></h1><p class="lead">{t("herop")}</p><div class="row">{s.btn("#swipe", t("wantwork"))}{s.btn(s.u("werkgevers"), t("wantstaff"), "ghost")}</div></div></article>'
        for k in B.ORDER:
            slug, clock, _, name, h, p, _w = SECTORS[k]
            fr += f'<article class="fr"><div class="fi">{s.img(SEC[k][0])}</div><div class="ft"><p class="cl"><time>{clock}</time>{s.x(name)}</p><h2 class="mega">{s.x(h)}</h2><p class="lead">{s.x(p)}</p><div class="row">{s.btn(s.u("sectoren/" + slug), t("nvac").format(sum(j[0] == k for j in JOBS)))}</div></div></article>'
        b = f'<section class="film"><div class="fst">{fr}<div class="clk" aria-hidden="true"><b>05</b><i>:</i><b>00</b></div><div class="bar" aria-hidden="true"><i></i></div></div></section>'
        stats = "".join(f'<div><dt>{t(k)}</dt><dd data-n="{n}">{n}</dd></div>' for k, n in (("st1", len(JOBS)), ("st2", 4), ("st3", 4), ("st4", 2015)))
        b += s.deck()
        b += f'<section class="emp"><div class="wrap two"><div class="shot">{s.img("crew", "", "(max-width:900px) 92vw, 50vw")}</div><div><h2 class="big">{t("emph")}</h2><p class="lead">{t("empp")}</p>{s.btn(s.u("werkgevers"), t("request"))}</div></div><div class="wrap"><dl class="stats">{stats}</dl></div></section>'
        b += s.route(STEPS, t("routeh"))
        hello = "".join(f'<span lang="{l}">{w}</span>' for l, w in (("nl", "Welkom"), ("en", "Welcome"), ("pt", "Bem-vindo"), ("ar", "أهلًا")))
        b += f'<section class="tongues"><div class="wrap"><div class="hello" aria-hidden="true">{hello}</div><h2 class="big">{t("langh")}</h2><p class="lead">{t("langp")}</p></div></section>'
        return s.page("", "", b + s.end(), "home")

    def p_about(s):
        m = f'<section class="trio"><div class="wrap">' + "".join(f'<div class="shot" data-sp="{v}">{s.img(n, "", "(max-width:900px) 46vw, 30vw")}</div>' for n, v in (("forklift", 40), ("glass", -50), ("door", 70))) + "</div></section>"
        return super().p_about().replace('<section class="perks">', m + '<section class="perks">', 1)

    def p_seek(s):
        return super().p_seek().replace('<section class="route">', f'<section class="wide-shot"><div class="shot">{s.img("stock")}</div></section><section class="route">', 1)

    def p_emp(s):
        return super().p_emp().replace('<section class="ask"', f'<section class="wide-shot"><div class="shot">{s.img("site")}</div></section><section class="ask"', 1)
