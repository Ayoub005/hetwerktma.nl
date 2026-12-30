"""Version C: thousands of dots, each one a person, find their place and form the work. Texts, jobs and photos are the same as in A."""
import build as B
from content import *
from foto import Foto

# every page has a scene of its own (src/scenes.js); the shapes of the home page are not used anywhere else
SHAPE = {"transport": "lift", "bouw": "dig", "schoonmaak": "spray", "beveiliging": "eye"}
PAGE = {"vacatures": "puzzle", "werkgevers": "crew", "werkzoekenden": "hands", "over-ons": "orbit", "contact": "phone", "sectoren": "sign", "404": "cones"}


class Punt(Foto):
    dir = "punten"
    kit = ["foto", "punt"]
    cls = "p rood"

    def head(s, h, p, sec, more="", drift=0):
        return f'<section class="pfh"><canvas class="dots" data-shape="{PAGE.get(s.slug) or SHAPE[sec]}" aria-hidden="true"></canvas><div class="wrap pht"><h1 class="huge">{h}</h1><p class="lead">{p}</p>{more}</div></section>'

    def askbg(s, photo): return ""
    def aside(s, shape): return f'<div class="fdots"><canvas class="dots" data-shape="{shape}" data-form aria-hidden="true"></canvas></div>'

    def end(s, n="", *a):   # only the home page closes with the logo
        return B.Site.end(s, n, *a).replace('<section class="end-cta">', '<section class="end-cta"><canvas class="dots" data-shape="' + {"": "ma", "2": "cup", "3": "lens", "4": "dial"}[n] + '" data-night aria-hidden="true"></canvas>')

    def film(s):
        t = s.t
        a = f'<article class="on first"><h1 class="mega"><span>{t("right1")}</span> <span>{t("right2")}</span></h1><p class="lead">{t("herop")}</p><div class="row">{s.btn("#swipe", t("wantwork"))}{s.btn(s.u("werkgevers"), t("wantstaff"), "ghost")}</div></article>'
        for k in B.ORDER:
            slug, clock, _, name, h, p, _w = SECTORS[k]
            a += f'<article><p class="cl"><time>{clock}</time>{s.x(name)}</p><h2 class="mega">{s.x(h)}</h2><p class="lead">{s.x(p)}</p><div class="row">{s.btn(s.u("sectoren/" + slug), t("nvac").format(sum(j[0] == k for j in JOBS)))}</div></article>'
        rail = "".join(f'<li><button data-go="{n}"><span>{nm}</span><time>{c}</time></button></li>' for n, (c, nm) in enumerate([("NL", "Het Werkt MA")] + [(SECTORS[k][1], s.x(SECTORS[k][3])) for k in B.ORDER]))
        return f'<section class="pf"><div class="pst"><canvas class="dots" data-film aria-hidden="true"></canvas><span class="pin" aria-hidden="true">Lijnden</span><div class="pt">{a}</div><ol class="rail">{rail}</ol></div></section>'

    def p_home(s):
        h = super().p_home()
        a = h.index('<section class="film">'); z = h.index("</section>", a) + 10
        return h[:a] + s.film() + h[z:]


class PuntOranje(Punt):
    """The same version C, in orange instead of red."""
    dir = "punten-oranje"
    cls = "p"
