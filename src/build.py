"""Builds the whole website into docs/.  Run:  python3 src/build.py"""
import json
import pathlib
import re
import shutil
from html import escape as e

from content import *
import ride
import world

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "docs"
PREVIEW = True  # True = hidden from Google. Set to False when the site goes live on hetwerktma.nl
ORDER = ["transport", "bouw", "schoonmaak", "beveiliging"]
WA = '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3a9 9 0 0 0-7.7 13.6L3 21l4.5-1.2A9 9 0 1 0 12 3Z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><path d="M9 8.2c-.9.6-1 1.7-.3 3a8.5 8.5 0 0 0 4 3.9c1.3.6 2.4.4 2.9-.6l-2-1.3-1 .8a5.5 5.5 0 0 1-2.5-2.5l.8-1z" fill="currentColor"/></svg>'
ARROW = '<svg class="i arr" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h15M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
# the owner's own logo (src/logo.json holds its exact letters): three people, the middle one in the accent colour
LOGO = json.loads((pathlib.Path(__file__).parent / "logo.json").read_text())
REGISTER = "https://www.normeringarbeid.nl/snakeurmerk/gecertificeerde-ondernemingen?q=&amp;filters%5Bsector%5D=&amp;filters%5Bkvk%5D=97096229&amp;filters%5Bnormen%5D="
MAPS = "https://www.google.com/maps/search/?api=1&amp;query=Tokyostraat+19-H+1175+RB+Lijnden"
def people(side, mid, a=58, b=70): return f'<g fill="none" stroke-linecap="round"><g stroke="{side}" stroke-width="{a}"><circle cx="1475" cy="1033" r="130"/><circle cx="2363" cy="1033" r="130"/><path d="{LOGO["side"]}"/></g><g stroke="{mid}" stroke-width="{b}"><circle cx="1918" cy="925" r="176"/><path d="M1578 1422A342 342 0 0 1 2259 1422"/></g></g>'
MARK = f'<svg viewBox="1160 710 1518 750" aria-hidden="true">{people("currentColor", "var(--accent)")}</svg>'
NAME = f'<svg class="nm" viewBox="354 1594 3166 386" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" d="{LOGO["het"]}"/><path fill="var(--accent)" fill-rule="evenodd" d="{LOGO["ma"]}"/></svg>'
FAV = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="1009 175 1820 1820"><rect x="1009" y="175" width="1820" height="1820" rx="400" fill="#0A1017"/>{people("#fff", "#FF7A1A", 88, 100)}</svg>'


def svg(body, w=8000, x=-600, extra=""):
    return f'<svg viewBox="{x} 0 {w} 900" {extra} aria-hidden="true">{body}</svg>'


def scene(inner, start, end, t0, t1, cls=""):
    """The living landscape. start/end = camera position, t0/t1 = time of day 0..1."""
    return f'''<div class="scene {cls}" data-from="{start}" data-to="{end}" data-t0="{t0}" data-t1="{t1}">
<div class="stage"><div class="sky s-dawn"></div><div class="sky s-day"></div><div class="sky s-dusk"></div><div class="sky s-night"></div>
<div class="sun"></div>
<div class="land"><div class="lay far">{svg(world.FAR, 3800)}</div><div class="lay mid">{svg(world.DEFS + '<g id="w">' + world.MID + '</g>')}</div>
</div>
<div class="tint"></div><div class="moon"></div>
<div class="land"><div class="lay mid lights">{svg('<g id="l">' + world.LIGHTS + '</g>')}</div><div class="truck">{svg(world.TRUCK, 440, 0, 'style="overflow:visible"').replace("0 0 440 900", "0 -168 440 168")}</div><div class="truck lights">{svg('<path d="M412 -50L760 -96V6L412 -40Z" fill="url(#beam)"/><circle cx="410" cy="-49" r="9" fill="#FFF6D8"/><rect x="-2" y="-60" width="7" height="16" fill="#FF4A3D"/>', 440, 0, 'style="overflow:visible"').replace("0 0 440 900", "0 -168 440 168")}</div></div>
{inner}</div></div>'''


def fluid(css):
    """px to rem (not in media queries), so the whole design grows on very big screens."""
    parts = re.split(r"(@media[^{]*\{)", css)
    f = lambda m: m[0] if abs(float(m[1])) < 4 else f"{float(m[1]) / 16:.5g}rem"
    return "".join(q if q.startswith("@media") else re.sub(r"(?<![\w#.])(-?\d*\.?\d+)px", f, q) for q in parts)


def crop(sector, h=460, w=640):
    x = {"transport": 1700, "bouw": 2960, "schoonmaak": 4460, "beveiliging": 5960}[sector]
    hh = 660 if sector in ("bouw", "schoonmaak", "beveiliging") else 420
    ww = int(hh * w / h)
    return f'<svg class="crop" viewBox="{x} {890 - hh} {ww} {hh}" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><use href="#w"/>' + ('<rect x="-600" y="0" width="8000" height="900" fill="#0B1430" opacity=".5"/><use href="#l"/>' if sector == "beveiliging" else "") + "</svg>"


class Site:
    foto = False
    dir = ""
    kit = []  # extra css/js on top of the base
    cls = ""

    def crop(s, k): return crop(k)
    def jobimg(s, i, k): return None

    def __init__(s, lang):
        s.l, s.i = lang, LANGS.index(lang)

    def t(s, k): return T[k][s.i]
    def x(s, tup): return tup[s.i]
    def u(s, slug=""): return f"{s.base}{s.l}/{slug + '/' if slug else ''}"
    def btn(s, href, txt, cls="", icon=ARROW): return f'<a class="btn {cls}" href="{href}"><span>{txt}</span>{icon}</a>'
    def wa(s, msg="msgq"):
        from urllib.parse import quote
        return f"https://wa.me/{PHONE}?text={quote(s.t(msg))}"

    # ---------- shell
    def page(s, slug, title, body, cls=""):
        t = s.t
        s_links = "".join(f'<a href="{s.u("sectoren/" + SECTORS[k][0])}">{s.x(SECTORS[k][3])}</a>' for k in ORDER)
        cur = lambda p: ' aria-current="page"' if slug == p else ""
        nav = f'''<a href="{s.u("vacatures")}"{cur("vacatures")}>{t("jobs")}</a><details class="dd"><summary>{t("sectors")}</summary><div>{s_links}</div></details>
<a href="{s.u("werkgevers")}"{cur("werkgevers")}>{t("employers")}</a><a href="{s.u("werkzoekenden")}"{cur("werkzoekenden")}>{t("seekers")}</a><a href="{s.u("over-ons")}"{cur("over-ons")}>{t("about")}</a><a href="{s.u("contact")}"{cur("contact")}>{t("contact")}</a>'''
        langs = "".join(f'<a lang="{l}" hreflang="{l}" href="{s.base}{l}/{slug + "/" if slug else ""}"{" aria-current=true" if l == s.l else ""}>{LANG_NAMES[l]}</a>' for l in LANGS)
        alts = "".join(f'<link rel="alternate" hreflang="{l}" href="https://www.hetwerktma.nl/{l}/{slug + "/" if slug else ""}">' for l in LANGS)
        jobs = [{"s": j[0], "c": s.x(SECTORS[j[0]][3]), "p": s.x(LOC[j[1]]), "n": s.x(j[2]), "d": s.x(j[3]), "i": s.jobimg(n, j[0])} for n, j in enumerate(JOBS)]
        js = {"need": t("need"), "badmail": t("badmail"), "tick": t("tick"), "wa": PHONE, "mail": MAIL, "jobs": jobs, "yes": t("yes"), "no": t("no"), "contract": t("contract"), "hours": t("hours"), "apply": t("apply"), "msg": t("msgapply"), "job": t("job"), "nvac": t("found"), "open": t("opennow"), "closed": t("closednow")}
        ttl = f"{title} | Het Werkt MA" if slug else f"Het Werkt MA | {t('h1a')} {t('h1b')}"
        return f'''<!doctype html>
<html lang="{s.l}" dir="{"rtl" if s.l == "ar" else "ltr"}"{f" class={chr(34)}{s.cls}{chr(34)}" if s.cls else ""}><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{ttl}</title><meta name="description" content="{e(t("meta"))}">{'<meta name="robots" content="noindex">' if PREVIEW else ""}
<meta property="og:title" content="{e(ttl)}"><meta property="og:description" content="{e(t("meta"))}"><meta name="theme-color" content="#0B1626">{alts}
<link rel="icon" href="{s.ab}assets/icon{"-rood" if "rood" in s.cls else ""}.svg"><link rel="preload" href="{s.ab}assets/archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{s.ab}assets/style.css?v=38">{"".join(f"<link rel=stylesheet href={s.ab}assets/{k}.css?v=38>" for k in s.kit)}{"<link rel=preconnect href=https://images.unsplash.com>" if s.foto else ""}<script>document.documentElement.classList.add("js");if(!matchMedia("(prefers-reduced-motion: reduce)").matches)document.documentElement.classList.add("live");if(/kleur=rood/.test(location.search))document.documentElement.classList.add("rood")</script></head>
<body class="{cls}"><a class="skip" href="#main">{t("skip")}</a>
<header class="top"><a class="logo" href="{s.u()}" aria-label="Het Werkt MA, {t("home")}">{MARK}{NAME}</a>
<nav class="nav" aria-label="{t("menu")}">{nav}</nav>
<details class="dd lang"><summary aria-label="{t("language")}: {LANG_NAMES[s.l]}">{s.l.upper()}</summary><div>{langs}</div></details>
<a class="btn sm cta" href="{s.u("werkgevers")}#aanvraag"><span>{t("request")}</span></a>
<button class="burger" aria-label="{t("menu")}" aria-expanded="false" aria-controls="mob"><i></i><i></i></button></header>
<div class="mob" id="mob" inert><nav aria-label="{t("menu")}"><a href="{s.u("vacatures")}">{t("jobs")}</a><a href="{s.u("werkzoekenden")}">{t("seekers")}</a><a href="{s.u("werkgevers")}">{t("employers")}</a><a href="{s.u("over-ons")}">{t("about")}</a><a href="{s.u("contact")}">{t("contact")}</a></nav><div class="msec">{s_links}</div><div class="mlang">{langs}</div></div>
<main id="main">{body}</main>
<footer><div class="wrap foot"><div><a class="logo" href="{s.u()}">{MARK}{NAME}</a><p>{t("meta")}</p><p>{t("zzpok")}</p>{s.cert("c-foot")}</div>
<div><h2>{t("sectors")}</h2>{s_links}</div>
<div><h2>{t("menu")}</h2><a href="{s.u("vacatures")}">{t("jobs")}</a><a href="{s.u("werkgevers")}">{t("employers")}</a><a href="{s.u("werkzoekenden")}">{t("seekers")}</a><a href="{s.u("over-ons")}">{t("about")}</a></div>
<div><h2>{t("contact")}</h2><a href="tel:+{PHONE}"><bdi>{PHONE_TXT}</bdi></a><a href="mailto:{MAIL}">{MAIL}</a><span><bdi>Tokyostraat 19-H</bdi><br><bdi>1175 RB Lijnden</bdi></span></div></div>
<div class="wrap legal"><span>© 2026 Het Werkt MA</span>{f"<span>KvK {KVK}</span>" if KVK else ""}{f"<span>BTW {BTW}</span>" if BTW else ""}<a href="{s.u("privacy")}">{t("privacy")}</a><a href="{s.u("voorwaarden")}">{t("terms")}</a><a href="{s.u("cookies")}">{t("cookies")}</a></div></footer>
<a class="wa" href="{s.wa()}" target="_blank" rel="noopener" aria-label="WhatsApp">{WA}</a>
{s.dialog()}
<script id="data" type="application/json">{json.dumps(js, ensure_ascii=False).replace("</", "<\\/")}</script><script src="{s.ab}assets/app.js?v=38" defer></script>{"".join(f"<script src={s.ab}assets/{k}.js?v=38 defer></script>" for k in s.kit)}</body></html>'''

    def dialog(s):
        t = s.t
        return f'''<dialog class="match" aria-labelledby="mt"><button class="x" data-close aria-label="{t("close")}">×</button><h2 id="mt">{t("match")}</h2><p>{t("matchp")}</p><p class="mj"></p>
<form data-msg="{e(t("msgapply"))}"><input type="hidden" name="job" data-label="{t("job")}">{s.field("name", "name")}{s.field("phone", "tel", "tel")}{s.consent()}{s.send()}</form><button class="plain" data-close>{t("keep")}</button></dialog>'''

    # ---------- form pieces
    def aside(s, shape): return ""   # version C: a shape of dots that fills up with the form
    def askbg(s, photo): return ""   # version A: a photo behind the form
    def prog(s): return f'<div class="fp wide" aria-hidden="true"><i></i><div class="ftruck">{svg(world.TRUCK.replace(chr(34) + "truck" + chr(34), chr(34) + "t3" + chr(34)), 440, 0).replace("0 0 440 900", "0 -168 440 168")}</div></div>'
    def ticks(s, a): return '<ul class="ticks">' + "".join(f"<li>{s.x(q)}</li>" for q in a) + "</ul>"
    def lines(s, a): return '<ul class="lines">' + "".join(f"<li><h3>{s.x(p)}</h3><p>{s.x(q)}</p></li>" for p, q in a) + "</ul>"
    def cert(s, cls=""):
        """The certificate marks of the owner (src/cert), always linked to his entry in the public register."""
        t = s.t
        return f'<a class="cert {cls}" href="{REGISTER}" target="_blank" rel="noopener"><span class="marks"><img src="{s.ab}assets/nen.svg" width="211" height="131" alt="NEN 4400-1" loading="lazy" decoding="async"><img src="{s.ab}assets/sna.png" width="704" height="642" alt="SNA, Stichting Normering Arbeid" loading="lazy" decoding="async"></span><span class="ct"><b>{t("snah")}</b><span>{t("certp")}</span></span></a>'

    def whyhome(s): return f'<section class="perks"><div class="wrap"><h2 class="big">{s.t("whyh")}</h2>{s.lines(WHYHOME)}{s.cert("c-wide")}</div></section>'

    def field(s, key, auto="", typ="text", req=True, wide=False, extra=""):
        if typ == "area": extra += ' data-grow'
        opt = "" if req else f' <small>({s.t("optional")})</small>'
        a = f'name="{key}" data-label="{s.t(key)}" {"required" if req else ""} {f"autocomplete={auto}" if auto else ""} {extra}'
        inp = f"<textarea rows=4 placeholder=' ' {a}></textarea>" if typ == "area" else f'<input type="{typ}" placeholder=" " {a}>'
        return f'<label class="f{" wide" if wide else ""}{" up date" if typ == "date" else ""}">{inp}<span>{s.t(key)}{opt}</span><i></i><em></em></label>'

    def select(s, key, opts, wide=False):
        return f'<label class="f sel{" wide" if wide else ""}"><select name="{key}" data-label="{s.t(key)}" required><option value="" hidden></option>' + "".join(f"<option>{o}</option>" for o in opts) + f"</select><span>{s.t(key)}</span><i></i><em></em></label>"

    def consent(s): return f'<label class="check wide"><input type="checkbox" required><b class="box" aria-hidden="true"><svg viewBox="0 0 24 24"><path pathLength="100" d="M5 13l4.5 4.5L19 7"/></svg></b><span>{s.t("consent")} <a href="{s.u("privacy")}">{s.t("readpriv")}</a><em></em></span></label>'
    def send(s): return f'<div class="send wide"><button class="btn" value="wa">{WA}<span>{s.t("viawa")}</span></button><button class="btn ghost" value="mail"><span>{s.t("viamail")}</span></button><p class="ok" role="status" data-ok="{e(s.t("opens"))}"></p></div>'

    # ---------- shared sections
    def deck(s):
        t = s.t
        chips = f'<button aria-pressed="true" data-f="">{t("all")}</button>' + "".join(f'<button aria-pressed="false" data-f="{k}">{s.x(SECTORS[k][3])}</button>' for k in ORDER)
        tpl = "".join(f'<template data-s="{k}">{s.crop(k) if not s.foto else ""}</template>' for k in ORDER)
        return f'''<section class="swipe" id="swipe"><div class="wrap sw"><div class="swt"><h2 class="big">{t("swh")}</h2><p class="lead">{t("swp")}</p><div class="chips" role="group" aria-label="{t("sector")}">{chips}</div><a class="tl" href="{s.u("vacatures")}#lijst">{t("list")} {ARROW}</a></div>
<div class="swd"><div class="deck" aria-live="polite"><div class="end"><h3>{t("deckend")}</h3><button class="btn" data-again><span>{t("again")}</span></button></div></div>
<div class="acts"><button class="act no" aria-label="{t("no")}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 5l14 14M19 5L5 19"/></svg></button><button class="act back" aria-label="{t("undo")}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5L4 10l5 5M4 10h10a6 6 0 0 1 0 12h-3"/></svg></button><button class="act yes" aria-label="{t("yes")}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 13l5 5L20 6"/></svg></button></div>{tpl}</div></div></section>'''

    def route(s, steps, head, photo=""):
        li = "".join(f'<li><span class="stop"></span><h3>{s.x(a)}</h3><p>{s.x(b)}</p></li>' for a, b in steps)
        return f'<section class="route"><div class="wrap"><h2 class="big">{head}</h2><div class="road"><div class="done"></div><div class="mini">{svg(world.TRUCK.replace(chr(34) + "truck" + chr(34), chr(34) + "t2" + chr(34)), 440, 0).replace("0 0 440 900", "0 -168 440 168")}</div></div><ol>{li}</ol></div></section>'

    def band(s):
        names = [s.x(j[2]) for j in JOBS]
        row = lambda a: "".join(f"<span>{n}</span>" for n in a)
        return f'<div class="band" aria-hidden="true"><div class="mq"><div>{row(names[:9])}</div><div>{row(names[:9])}</div></div><div class="mq rev"><div>{row(names[9:])}</div><div>{row(names[9:])}</div></div></div>'

    def end(s, n="", one=None, two=None):
        """The closing words. Every page that has them says something of its own (n = number of the text)."""
        t = s.t
        return f'<section class="end-cta"><div class="wrap"><h2 class="huge">{t("endh" + n)}</h2><p class="lead">{t("endp" + n)}</p><div class="row">{one or s.btn(s.wa("msgapply"), "WhatsApp", "", WA)}{two or s.btn("tel:+" + PHONE, t("callus"), "ghost")}</div></div></section>'

    def climb(s, steps, head):
        return f'<section class="climb"><div class="wrap"><h2 class="big">{head}</h2><ol>' + "".join(f"<li><h3>{s.x(a)}</h3><p>{s.x(c)}</p></li>" for a, c in steps) + "</ol></div></section>"

    def head(s, h, p, sec, more="", drift=260):
        _, _, cam, *_ = SECTORS[sec]
        cam += 230 if sec == "bouw" else 0
        tt = {"transport": .25, "bouw": .5, "schoonmaak": .75, "beveiliging": 1}[sec]
        return scene(f'<div class="wrap hero"><h1 class="huge stretch">{h}</h1><p class="lead">{p}</p>{more}</div>', cam, cam + drift, tt, min(1, tt + .06), "short k" + sec)

    # ---------- pages
    def p_home(s):
        t = s.t
        panels = f'<div class="panel intro on"><h1 class="mega stretch"><span>{t("h1a")}</span> <span>{t("h1b")}</span></h1><p class="lead">{t("herop")}</p><div class="row">{s.btn("#swipe", t("wantwork"))}{s.btn(s.u("werkgevers"), t("wantstaff"), "ghost")}</div></div>'
        for k in ORDER:
            slug, clock, _, name, h, p, _w = SECTORS[k]
            n = sum(j[0] == k for j in JOBS)
            panels += f'<div class="panel"><p class="cl"><time>{clock}</time> {s.x(name)}</p><h2 class="huge">{s.x(h)}</h2><p class="lead">{s.x(p)}</p><div class="row">{s.btn(s.u("sectoren/" + slug), t("nvac").format(n))}</div></div>'
        stats = "".join(f'<div><dt>{t(k)}</dt><dd data-n="{n}">{n}</dd></div>' for k, n in (("st1", len(JOBS)), ("st2", 4), ("st3", 4), ("st4", 2025)))
        hello = "".join(f'<span lang="{l}">{w}</span>' for l, w in (("nl", "Welkom"), ("en", "Welcome"), ("pt", "Bem-vindo"), ("ar", "أهلًا")))
        dial = "".join(f'<li><button type="button" aria-label="{c}, {e(n)}">{c}</button></li>' for c, n in [("05:00", "Het Werkt MA")] + [(SECTORS[k][1], s.x(SECTORS[k][3])) for k in ORDER])
        b = f'<section class="drive">{scene(panels + f"""<div class="hint" aria-hidden="true">{t("ride")}</div><ol class="dial">{dial}</ol>""", 0, 0, 0, 1, "long")}</section>'
        signs = "".join(f'<div class="sign" style="--y:{y}"><p class="cl"><time>{SECTORS[k][1]}</time> {s.x(SECTORS[k][3])}</p><h2>{s.x(SECTORS[k][4])}</h2><p>{s.x(SECTORS[k][5])}</p>{s.btn(s.u("sectoren/" + SECTORS[k][0]), t("nvac").format(sum(j[0] == k for j in JOBS)), "sm")}</div>' for k, y in zip(ORDER, (600, 1440, 2330, 3220)))
        b += f'<section class="ride"><div class="gate"><h1 class="mega stretch"><span>{t("h1a")}</span> <span>{t("h1b")}</span></h1><p class="lead">{t("herop")}</p><div class="row">{s.btn("#swipe", t("wantwork"))}{s.btn(s.u("werkgevers"), t("wantstaff"), "ghost")}</div></div><div class="map" style="--mh:{ride.H}"><div class="ground">{ride.BASE}<div class="light"></div>{ride.LIT}</div><div class="hold">{ride.TRUCK}</div>{signs}</div></section>'
        b += s.deck() + s.band()
        b += f'<section class="emp"><div class="wrap two"><div><h2 class="big">{t("emph")}</h2><p class="lead">{t("empp")}</p>{s.btn(s.u("werkgevers"), t("request"))}</div><dl class="stats">{stats}</dl></div></section>'
        b += s.whyhome()
        b += s.route(STEPS, t("routeh"))
        b += f'<section class="tongues"><div class="wrap"><div class="hello" aria-hidden="true">{hello}</div><h2 class="big">{t("langh")}</h2><p class="lead">{t("langp")}</p></div></section>'
        return s.page("", "", b + s.end(), "home")

    def p_jobs(s):
        t = s.t
        rows = "".join(f'<li data-s="{j[0]}" data-q="{e((s.x(j[2]) + " " + s.x(SECTORS[j[0]][3]) + " " + s.x(LOC[j[1]]) + " " + s.x(j[3])).lower())}"><h3>{s.x(j[2])}</h3><p>{s.x(j[3])}</p><span class="meta">{s.x(LOC[j[1]])}<br>{t("contract")}<br>{t("hours")}</span><button class="btn sm" data-job="{e(s.x(j[2]))}"><span>{t("apply")}</span>{ARROW}</button></li>' for j in JOBS)
        opts = f'<option value="">{t("all")}</option>' + "".join(f'<option value="{k}">{s.x(SECTORS[k][3])}</option>' for k in ORDER)
        lst = f'<section class="jobs" id="lijst"><div class="wrap"><h2 class="big">{t("alljobs")}</h2><div class="filter"><label><span>{t("search")}</span><input type="search" id="q"></label><label><span>{t("sector")}</span><select id="fs">{opts}</select></label></div><p class="count" role="status"><b>{len(JOBS)}</b> {t("found")}</p><ul>{rows}</ul><p class="none" hidden>{t("none")}</p></div></section>'
        return s.page("vacatures", t("jobs"), s.head(t("vach"), t("vacp"), "transport") + s.deck() + lst + s.end("3", None, s.btn(s.u("werkzoekenden") + "#aanmelden", t("signup"), "ghost")))

    def p_emp(s):
        t = s.t
        sv = "".join(f'<li><h3>{s.x(a)}</h3><p>{s.x(b)}</p>{s.ticks(l)}</li>' for (a, b), l in zip(SERVICES, SERVLIST))
        wy = "".join(f'<li><h3>{s.x(a)}</h3><p>{s.x(b)}</p></li>' for a, b in WHY)
        z = "".join(f'<div><h3>{s.x(a)}</h3><p>{s.x(b)}</p></div>' for a, b in ZZP)
        form = f'<section class="ask" id="aanvraag">{s.askbg("plan")}<div class="wrap two"><div><h2 class="big">{t("formh")}</h2><p class="lead">{t("formp")}</p><output class="crew" aria-hidden="true"></output>{s.aside("team")}</div><form data-msg="{e(t("msgstaff"))}">{s.prog()}{s.field("company", "organization")}{s.field("person", "name")}{s.field("phone", "tel", "tel")}{s.field("email", "email", "email", False)}{s.select("sector", [s.x(SECTORS[k][3]) for k in ORDER]).replace('"f sel"', '"f sel wide"', 1)}<div class="wide num"><label for="n">{t("howmany")}</label><div><button type="button" data-d="-1" aria-label="{t("less")}"></button><input class="hm" id="n" name="n" type="text" inputmode="numeric" pattern="[0-9]*" autocomplete="off" maxlength="5" value="5" data-label="{t("howmany")}"><button type="button" data-d="1" aria-label="{t("more")}"></button></div></div>{s.field("start", "", "date", False)}{s.field("where", "", "text", False)}{s.field("message", "", "area", False, True)}{s.consent()}{s.send()}</form></div></section>'
        b = s.head(t("eh"), t("ep"), "bouw", f'<div class="row">{s.btn("#aanvraag", t("request"))}</div>')
        b += f'<section class="perks"><div class="wrap"><div class="side"><h2 class="big">{t("whye")}</h2>{s.cert("c-side")}</div><ul class="way w-slip">{wy}</ul></div></section><section class="serv"><div class="wrap"><h2 class="big">{t("servh")}</h2><ul>{sv}</ul></div></section>' + form
        b += s.route(ESTEPS, t("howh"), "plan") + f'<section class="zzp"><div class="wrap"><h2 class="big">{t("zzph")}</h2><div class="vs">{z}</div><a class="tl" href="https://www.abu.nl/cao" target="_blank" rel="noopener">{t("caolink")} {ARROW}</a></div></section>'
        return s.page("werkgevers", t("employers"), b)

    def p_seek(s):
        t = s.t
        pk = "".join(f'<li><h3>{s.x(a)}</h3><p>{s.x(b)}</p></li>' for a, b in PERKS)
        form = f'<section class="ask" id="aanmelden">{s.askbg("forklift")}<div class="wrap two"><div><h2 class="big">{t("signup")}</h2><p class="lead">{t("cvnote")}</p>{s.ticks(FREE)}{s.aside("badge")}</div><form data-msg="{e(t("msgapply"))}">{s.prog()}{s.field("name", "name")}{s.field("phone", "tel", "tel")}{s.field("email", "email", "email", False)}{s.select("job", [s.x(j[2]) for j in sorted(JOBS, key=lambda j: ORDER.index(j[0]))])}{s.field("message", "", "area", False, True)}{s.consent()}{s.send()}</form></div></section>'
        b = s.head(t("wh"), t("wp"), "schoonmaak", f'<div class="row">{s.btn("#aanmelden", t("signup"))}{s.btn(s.u("vacatures"), t("viewjobs"), "ghost")}</div>')
        b += f'<section class="perks"><div class="wrap"><h2 class="big">{t("whatyou")}</h2><ul class="way w-talk">{pk}</ul></div></section>' + s.climb(STEPS, t("four")) + form
        return s.page("werkzoekenden", t("seekers"), b)

    def p_about(s):
        t = s.t
        v = "".join(f'<li><h3>{s.x(a)}</h3><p>{s.x(b)}</p></li>' for a, b in VALUES)
        sn = "".join(f"<li>{s.x(a)}</li>" for a in SNA)
        b = s.head(t("ah"), t("ap"), "transport") + f'<section class="story"><div class="wrap"><p class="say">{t("a1")}</p><p class="say">{t("a2")}</p><p class="say">{t("a3")}</p></div></section>' + "<section class=nums><div class=wrap><dl class=stats>" + "".join(f"<div><dt>{s.x(l)}</dt><dd>" + (f"<span data-n={n}>{n}</span>{x}" if n else x) + "</dd></div>" for n, x, l in STATS) + "</dl></div></section>"
        b += f'<section class="perks"><div class="wrap"><h2 class="big">{t("valh")}</h2><ul class="way w-four">{v}</ul></div></section><section class="sna"><div class="wrap two"><div class="seal">{s.cert("c-large")}</div><div><h2 class="big">{t("snah")}</h2><p class="lead">{t("snap")}</p><ul class="ticks">{sn}</ul></div></div></section>'
        return s.page("over-ons", t("about"), b + s.end("2", s.btn(MAPS + '" target="_blank" rel="noopener', t("maps")), s.btn(s.wa(), "WhatsApp", "ghost", WA)))

    def p_contact(s):
        t = s.t
        d = t("days").split("|")
        b = s.head(t("ch"), t("cp"), "beveiliging", f'<div class="row">{s.btn(s.wa(), "WhatsApp", "", WA)}{s.btn("tel:+" + PHONE, f"<bdi>{PHONE_TXT}</bdi>", "ghost", "")}</div>')
        b += f'<section class="ask">{s.askbg("office")}<div class="wrap two"><div class="info"><p class="now"></p><div class="igrid"><div><h2>{t("openh")}</h2><table><tr><th>{d[0]}</th><td><bdi>08:00 – 18:00</bdi></td></tr><tr><th>{d[1]}</th><td><bdi>09:00 – 13:00</bdi></td></tr><tr><th>{d[2]}</th><td>{d[3]}</td></tr></table></div><div><h2>{t("address")}</h2><p><bdi>Tokyostraat 19-H</bdi><br><bdi>1175 RB Lijnden</bdi><br>{t("country")}</p></div><div><h2>{t("phoneh")}</h2><p><a href="tel:+{PHONE}"><bdi>{PHONE_TXT}</bdi></a></p></div><div><h2>{t("email")}</h2><p><a href="mailto:{MAIL}">{MAIL}</a></p></div></div><a class="tl" target="_blank" rel="noopener" href="{MAPS}">{t("maps")} {ARROW}</a>{s.aside("plane")}</div><form data-msg="{e(t("msgq"))}"><div class="wide fh"><h2 class="big">{t("writeh")}</h2><p>{t("writep")}</p></div>{s.prog()}{s.field("first", "given-name")}{s.field("last", "family-name")}{s.field("email", "email", "email", False)}{s.field("phone", "tel", "tel")}{s.select("subject", [t("wantwork"), t("wantstaff"), t("question"), t("complaint")], True)}{s.field("message", "", "area", True, True)}{s.consent()}{s.send()}</form></div></section>'
        return s.page("contact", t("contact"), b)

    def p_sector(s, k):
        t = s.t
        slug, clock, _, name, h, p, why = SECTORS[k]
        w = "".join(f"<li><h3>{s.x(a)}</h3><p>{s.x(b)}</p></li>" for a, b in why)
        rows = "".join(f'<li><h3>{s.x(j[2])}</h3><p>{s.x(j[3])}</p><span class="meta">{s.x(LOC[j[1]])}<br>{t("contract")}<br>{t("hours")}</span><button class="btn sm" data-job="{e(s.x(j[2]))}"><span>{t("apply")}</span>{ARROW}</button></li>' for j in JOBS if j[0] == k)
        oth = "".join(f'<a class="pic sk-{o}" href="{s.u("sectoren/" + SECTORS[o][0])}">{s.crop(o)}<span><time>{SECTORS[o][1]}</time>{s.x(SECTORS[o][3])}</span></a>' for o in ORDER if o != k)
        b = s.head(s.x(name), s.x(p), k, f'<div class="row">{s.btn("#lijst", t("viewjobs"))}{s.btn(s.u("werkgevers") + "#aanvraag", t("request"), "ghost")}</div>')
        b += f'<section class="perks"><div class="wrap"><h2 class="big">{s.x(SECHEAD[k][0])}</h2><ul class="way w-{k}">{w}</ul></div></section><section class="jobs" id="lijst"><div class="wrap"><h2 class="big">{s.x(SECHEAD[k][1])}</h2><ul>{rows}</ul></div></section><section class="others"><div class="wrap"><h2 class="big">{t("other")}</h2><div class="pics">{oth}</div></div></section>'
        return s.page("sectoren/" + slug, s.x(name), b)

    def p_sectors(s):
        pics = "".join(f'<a class="pic sk-{o}" href="{s.u("sectoren/" + SECTORS[o][0])}">{s.crop(o)}<span><time>{SECTORS[o][1]}</time>{s.x(SECTORS[o][3])}</span></a>' for o in ORDER)
        return s.page("sectoren", s.t("sectors"), s.head(s.t("sectors"), s.t("herop"), "bouw") + f'<section class="others"><div class="wrap"><div class="pics four">{pics}</div></div></section>' + s.end("4"))

    def p_legal(s, slug, key):
        body = "".join(f"<h2>{s.x(a)}</h2><p>{s.x(b)}</p>" for a, b in LEGAL[slug])
        return s.page(slug, s.t(key), f'<section class="doc"><div class="wrap"><h1 class="huge">{s.t(key)}</h1><p class="draft">{s.t("draft")}</p>{body}</div></section>', "plain-top")

    def p_404(s):
        return s.page("404", s.t("nf"), s.head(s.t("nf"), s.t("nfp"), "beveiliging", f'<div class="row">{s.btn(s.u(), s.t("backhome"))}</div>'))

    def build(s):
        pages = {"": s.p_home, "vacatures": s.p_jobs, "werkgevers": s.p_emp, "werkzoekenden": s.p_seek, "over-ons": s.p_about, "contact": s.p_contact, "sectoren": s.p_sectors,
                 "privacy": lambda: s.p_legal("privacy", "privacy"), "voorwaarden": lambda: s.p_legal("voorwaarden", "terms"), "cookies": lambda: s.p_legal("cookies", "cookies")}
        for k in ORDER: pages["sectoren/" + SECTORS[k][0]] = lambda k=k: s.p_sector(k)
        for slug, fn in pages.items():
            s.slug = slug
            s.base = "../" * (1 + len([q for q in slug.split("/") if q]))
            s.ab = s.base + ("../" if s.dir else "")
            d = OUT / s.dir / s.l / slug
            d.mkdir(parents=True, exist_ok=True)
            (d / "index.html").write_text(fn(), encoding="utf-8")
        return list(pages)


def main():
    for l in LANGS: shutil.rmtree(OUT / l, ignore_errors=True)
    for l in LANGS: slugs = Site(l).build()
    from foto import Foto
    class Rood(Site):
        dir, cls = "rood", "rood"
        def page(s, *a, **k): return re.sub(r'<[^>]*class="brands?"[^>]*>', lambda m: m[0].replace("#FF7A1A", "#E3172E"), super().page(*a, **k))
    class FotoRood(Foto): dir, cls = "foto-rood", (Foto.cls + " rood").strip()
    for V in (Rood, Foto, FotoRood):
        shutil.rmtree(OUT / V.dir, ignore_errors=True)
        for l in LANGS: V(l).build()
    from punt import Punt, PuntOranje
    for V in (Punt, PuntOranje):
        shutil.rmtree(OUT / V.dir, ignore_errors=True)
        for l in LANGS: V(l).build()
    for f in ("app.js", "foto.js"): shutil.copy(ROOT / "src" / f, OUT / "assets" / f)
    (OUT / "assets/punt.js").write_text((ROOT / "src/punt.js").read_text().replace("/*NL*/[]", (ROOT / "src/nl.json").read_text()).replace("/*SCENES*/", (ROOT / "src/scenes.js").read_text()).replace("/*LOGO*/{}", (ROOT / "src/logo.json").read_text()))
    for f in ("style.css", "foto.css", "punt.css"): (OUT / "assets" / f).write_text(fluid((ROOT / "src" / f).read_text()))
    for f in ("nen.svg", "sna.png"): shutil.copy(ROOT / "src/cert" / f, OUT / "assets" / f)
    (OUT / "assets/icon.svg").write_text(FAV)
    (OUT / "assets/icon-rood.svg").write_text(FAV.replace("#FF7A1A", "#E3172E"))
    (OUT / "index.html").write_text('<!doctype html><html lang="nl"><meta charset="utf-8"><title>Het Werkt MA</title><meta name="robots" content="noindex"><script>var l=(navigator.language||"nl").slice(0,2);location.replace((["en","pt","ar"].indexOf(l)<0?"nl":l)+"/"+location.search)</script><meta http-equiv="refresh" content="1;url=nl/"><a href="nl/">Het Werkt MA</a></html>')
    for d in ("rood", "foto", "foto-rood", "punten", "punten-oranje"): (OUT / d / "index.html").write_text((OUT / "index.html").read_text())
    n = Site("nl"); n.base = n.ab = "/hetwerktma.nl/" if PREVIEW else "/"; n.slug = "404"
    (OUT / "404.html").write_text(n.p_404())
    (OUT / ".nojekyll").write_text("")
    (OUT / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: https://www.hetwerktma.nl/sitemap.xml\n")
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>https://www.hetwerktma.nl/{l}/{q + '/' if q else ''}</loc></url>" for l in LANGS for q in slugs) + "</urlset>")
    print(len(slugs) * len(LANGS), "pages built, six times: drawn (/, /rood/), photos (/foto/, /foto-rood/), dots (/punten-oranje/, /punten/ = red)")


if __name__ == "__main__":
    main()
