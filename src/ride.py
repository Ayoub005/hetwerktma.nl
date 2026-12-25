"""Phone version of the landscape: the same trip seen from above. The road runs DOWN, like your finger.
Phone screen = x 0..390. Drawn from x=-300 to 690 so tablets are filled too. Height = H."""
import math
import random
random.seed(11)
H = 4060


def cx(y): return 195 - 88 * math.cos(math.pi * (y - 1050) / 880)   # same formula in app.js


def r(x, y, w, h, f, e=""): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" {e}/>'
def c(x, y, q, f, e=""): return f'<circle cx="{x}" cy="{y}" r="{q}" fill="{f}" {e}/>'
def p(d, f, e=""): return f'<path d="{d}" fill="{f}" {e}/>'
def ln(d, s, w, e=""): return f'<path d="{d}" fill="none" stroke="{s}" stroke-width="{w}" {e}/>'
def shadow(x, y, w, h, d=14): return p(f"M{x} {y}h{w}l{d} {d}v{h}h{-w}l{-d} {-d}z", "#0B1626", 'opacity=".28"')


def tree(x, y, q, f="#3C7F58"): return c(x + 6, y + 7, q, "#0B1626", 'opacity=".25"') + c(x, y, q, f) + c(x - q * .25, y - q * .25, q * .58, "#529A6E")
def man(x, y, hat="#FFC233", vest="#FF7A1A"): return f'<ellipse cx="{x + 3}" cy="{y + 4}" rx="11" ry="7" fill="#0B1626" opacity=".3"/><ellipse cx="{x}" cy="{y}" rx="11" ry="6.5" fill="{vest}"/>' + c(x, y, 5.5, hat)


def car(x, y, f, a=0): return f'<g transform="translate({x} {y}) rotate({a})"><rect x="-11" y="-22" width="22" height="44" rx="7" fill="{f}"/><rect x="-8" y="-11" width="16" height="9" rx="2" fill="#1F3447"/><rect x="-8" y="8" width="16" height="7" rx="2" fill="#1F3447"/></g>'


g, top, lit = [], [], []
a, t, l = g.append, top.append, lit.append
# ---- fields, tulips, canals
a(r(-300, 0, 990, 820, "#76AD5F"))
for i, y in enumerate(range(0, 800, 64)): a(r(-300, y, 990, 32, "#6CA357"))
for i, col in enumerate(["#E3344A", "#FFC233", "#FF7FA8", "#8B4FC0", "#FF7A1A", "#F6F0E4", "#E3344A", "#FFC233", "#FF7FA8", "#8B4FC0"]):
    x = -170 + i * 34
    a(r(x, 70, 26, 300, "#4F8B46")); a(ln(f"M{x + 7} 74V368M{x + 19} 74V368", col, 9, 'stroke-dasharray="5 3"'))
a(r(-300, 392, 990, 30, "#6DB7D8")); a(ln("M-300 400H690M-300 414H690", "#A9DAEC", 2, 'stroke-dasharray="26 34"'))
a(r(cx(407) - 62, 386, 124, 42, "#B98A5E"))
for x, y in [(300, 96), (352, 150), (306, 208), (40, 500), (84, 556), (30, 610)]:
    a(f'<g transform="translate({x} {y}) rotate({(x * 7) % 90 - 45})"><ellipse rx="17" ry="9" fill="#fff"/><ellipse cx="4" rx="7" ry="6" fill="#26313F"/><circle cx="20" r="6" fill="#26313F"/></g>')
sail = "".join(f'<g transform="rotate({k})"><rect x="-3" y="-58" width="6" height="58" fill="#7A4B35"/><rect x="3" y="-56" width="13" height="42" fill="#F6F0E4"/></g>' for k in (0, 90, 180, 270))
t(c(332, 582, 36, "#0B1626", 'opacity=".28"') + c(322, 572, 34, "#7A4B35") + c(322, 572, 22, "#2F3B47") + f'<g transform="translate(322 572)"><g class="spin">{sail}</g></g>')
a(shadow(-10, 446, 74, 40)); a(r(-10, 446, 74, 40, "#C6553C") + r(-10, 464, 74, 4, "#8E3826"))
# ---- transport: distribution centre
a(r(-300, 800, 990, 620, "#AEB8C2"))
a(shadow(212, 850, 420, 400, 20)); a(r(212, 850, 420, 400, "#EEF2F5")); a(r(212, 850, 12, 400, "#FF7A1A", 'class="brand"'))
for y in range(880, 1240, 60): a(r(300, y, 60, 26, "#BFE0EF")); a(r(450, y, 60, 26, "#BFE0EF"))
a(f'<text transform="translate(272 1230) rotate(-90)" font-size="42" font-weight="800" class="wt" fill="#0B1626">HET WERKT MA</text>')
for i, y in enumerate((872, 936, 1000, 1064, 1128, 1192)):
    a(r(206, y, 8, 44, "#26313F"))
    if i in (1, 4): a(shadow(166, y + 3, 44, 36, 6) + r(166, y + 3, 44, 36, "#fff") + r(166, y + 3, 44, 8, "#FF7A1A", 'class="brand"'))
for x, y in [(176, 1010), (176, 1036), (190, 1290), (222, 1290), (254, 1290), (222, 1318)]: a(r(x, y, 22, 18, "#D9A76B") + ln(f"M{x} {y + 9}h22", "#A87440", 2))
t('<g class="fk"><rect x="300" y="1296" width="40" height="24" rx="5" fill="#FFC233"/><rect x="340" y="1299" width="20" height="4" fill="#26313F"/><rect x="340" y="1313" width="20" height="4" fill="#26313F"/><circle cx="316" cy="1308" r="7" fill="#fff"/><rect x="345" y="1298" width="20" height="20" fill="#D9A76B"/></g>'); t(man(192, 1076)); t(man(36, 1180, "#fff"))
for k, y in enumerate(range(860, 1330, 58)): a(car(10, y, ["#C94F5A", "#fff", "#2BA8A0", "#33465C"][k % 4], 90)) if k % 3 else None
# ---- construction site
a(r(-300, 1420, 990, 860, "#C9AE86"))
for _ in range(70): a(c(random.randint(-290, 680), random.randint(1430, 2270), random.randint(3, 12), "#BD9F75"))
a(shadow(-120, 1740, 320, 330, 18)); a(r(-120, 1740, 320, 330, "#C3CBD2")); a(ln("M-120 1822H200M-120 1904H200M-120 1986H200M-40 1740V2070M40 1740V2070M120 1740V2070", "#A5B0BA", 4))
for y in (1740, 1822, 1904, 1986, 2060):
    for x in (-40, 32, 112, 188): a(r(x, y, 14, 14, "#6F7D8B"))
a(r(48, 1836, 64, 60, "#C6553C") + ln("M48 1850h64M48 1866h64M48 1882h64", "#A9442E", 2)); a(r(126, 1918, 56, 60, "#8FC3E0"))
for x, y, h, v in [(28, 1790, "#FFC233", "#FF7A1A"), (150, 1870, "#fff", "#FF7A1A"), (90, 2020, "#FF7A1A", "#FFC233"), (176, 2020, "#FFC233", "#FF7A1A")]: t(man(x, y, h, v))
a(shadow(36, 2120, 120, 44) + r(36, 2120, 120, 44, "#2C6FA8") + ln("".join(f"M{x} 2120v44" for x in range(48, 156, 12)), "#245C8C", 3)); a(shadow(50, 2184, 120, 44) + r(50, 2184, 120, 44, "#FF7A1A"))
a(p("M330 1560q50 -30 70 20q30 50 -20 70q-60 20 -70 -20q-20 -40 20 -70z", "#E0C79B")); a(p("M350 1580q30 -12 40 16q14 30 -14 38q-34 8 -38 -16q-6 -26 12 -38z", "#EFDCB6"))
t('<g transform="translate(84 1610)"><rect x="-26" y="-22" width="12" height="44" rx="4" fill="#26313F"/><rect x="14" y="-22" width="12" height="44" rx="4" fill="#26313F"/><g class="dg"><rect x="-17" y="-18" width="34" height="36" rx="5" fill="#FFC233"/><rect x="-13" y="-6" width="13" height="18" fill="#BFE0EF"/><path d="M6 -14V-66" stroke="#FFC233" stroke-width="10"/><path d="M-6 -78h24v16h-24z" fill="#26313F"/></g></g>')
truss = "M-10 0H190M-10 14H190" + "".join(f"M{x} 0l10 14l10 -14" for x in range(0, 180, 20))
t(f'<g transform="translate(12 1946)"><g id="jib"><g opacity=".22" transform="translate(16 22)"><rect x="-70" y="-8" width="262" height="16" fill="#0B1626"/></g><g transform="translate(0 -7)" >{ln(truss, "#FF7A1A", 4, chr(99) + "lass=" + chr(34) + "brands" + chr(34))}</g><rect x="-74" y="-13" width="36" height="26" fill="#59687A"/><rect x="-44" y="-4" width="40" height="8" fill="#FF7A1A" class="brand"/><rect x="138" y="-26" width="16" height="52" fill="#8A96A3"/><path d="M146 -26V26" stroke="#26313F" stroke-width="2"/><rect x="-14" y="-14" width="28" height="28" fill="#EAF2F8" stroke="#59687A" stroke-width="4"/></g></g>')
# ---- city: office roof, canal, floor cleaning
a(r(-300, 2280, 990, 880, "#B9C0C8"))
a(r(332, 2280, 62, 880, "#4C93B5")); a(ln("M346 2280V3160M376 2280V3160", "#8CC3DA", 2, 'stroke-dasharray="24 40"')); a(r(326, 2280, 6, 880, "#EEF2F5")); a(r(394, 2280, 6, 880, "#EEF2F5"))
t('<g id="boat"><path d="M349 0q14 -26 28 0v52q-14 10 -28 0z" fill="#7A4B35"/><rect x="353" y="6" width="20" height="38" rx="4" fill="#F6F0E4"/><circle cx="363" cy="36" r="5" fill="#C98B62"/></g>')
for i, y in enumerate(range(2300, 3150, 62)): a(shadow(406, y, 90, 56, 8) + r(406, y, 90, 56, ["#A9442E", "#33465C", "#7A4B35", "#8E3826"][i % 4]) + r(449, y, 3, 56, "#ffffff55"))
a(shadow(184, 2640, 128, 330, 16)); a(r(184, 2640, 128, 330, "#22415E")); a(r(192, 2648, 112, 314, "#2F567A"))
for y in range(2660, 2800, 34):
    for x in (202, 252): a(r(x, y, 44, 28, "#16324C") + ln(f"M{x + 15} {y}v28M{x + 29} {y}v28M{x} {y + 14}h44", "#4C7EA8", 1.5))
a(r(204, 2820, 88, 78, "#BFE0EF") + ln("M204 2846h88M204 2872h88M233 2820v78M262 2820v78", "#fff", 3)); a(r(206, 2914, 34, 34, "#8A96A3") + c(223, 2931, 12, "#59687A")); a(r(252, 2914, 34, 34, "#8A96A3") + c(269, 2931, 12, "#59687A"))
t(r(166, 2730, 20, 70, "#FFC233") + ln("M186 2738h14M186 2792h14", "#26313F", 4) + man(175, 2748, "#fff") + man(175, 2780, "#fff", "#2BA8A0"))
a(r(176, 3010, 146, 104, "#8D97A1")); a('<rect id="clean" x="180" y="3014" width="138" height="96" fill="#EEF7FB"/>')
t('<g id="bot"><rect x="180" y="-14" width="138" height="8" rx="4" fill="#2BA8A0"/><rect x="226" y="-40" width="46" height="34" rx="9" fill="#2BA8A0"/><ellipse cx="249" cy="-46" rx="12" ry="7" fill="#FF7A1A"/><circle cx="249" cy="-46" r="6" fill="#C98B62"/></g>')
for x, y, q in [(26, 2330, 20), (-14, 2380, 24), (300, 2590, 15), (22, 3080, 20), (-10, 3130, 22), (30, 1470, 15), (-60, 1500, 20)]: t(tree(x, y, q))
# ---- airport
a(r(-300, 3160, 990, 900, "#8D99A5")); a(r(-300, 3160, 990, 60, "#5E9060"))
a(r(-300, 3790, 990, 110, "#4A5765")); a(ln("M-300 3845H690", "#fff", 5, 'stroke-dasharray="36 28"')); a(ln("M20 3340C120 3400 120 3560 60 3790", "#FFC233", 4))
a(shadow(-120, 3400, 150, 330, 16)); a(r(-120, 3400, 150, 330, "#E1E7EC")); a(r(-120, 3400, 150, 12, "#FF7A1A", 'class="brand"'))
for y in range(3430, 3710, 40): a(r(-60, y, 78, 20, "#7FB4D2")); l(r(-60, y, 78, 20, "#FFE0A0"))
plane = '<path d="M0 -92q13 12 13 40V50q0 22 -13 40q-13 -18 -13 -40V-52q0 -28 13 -40z" fill="#fff"/><path d="M12 -20L104 28v18L12 26zM-12 -20L-104 28v18L-12 26z" fill="#DDE4EA"/><path d="M8 62l36 20v12l-36 -8zM-8 62l-36 20v12l36 -8z" fill="#FF7A1A" class="brand"/><rect x="42" y="0" width="13" height="26" rx="6" fill="#59687A"/><rect x="-55" y="0" width="13" height="26" rx="6" fill="#59687A"/><path d="M-9 -66q9 -12 18 0l-2 10h-14z" fill="#2E5876"/>'
t(f'<g transform="translate(120 3560) rotate(-62) scale(.92)"><g transform="translate(12 -10)" opacity=".28" style="filter:brightness(0)">{plane}</g>{plane}</g>')
t(ln("M-300 3292H690", "#D5DEE8", 3) + "".join(c(x, 3292, 4, "#59687A") for x in range(-290, 690, 45)))
a(shadow(346, 3420, 74, 74, 30) + c(383, 3457, 38, "#E1E7EC") + c(383, 3457, 25, "#2E5876") + c(383, 3457, 12, "#E1E7EC")); l(c(383, 3457, 25, "#FFD98A") + c(383, 3457, 12, "#C9B27B") + c(383, 3457, 5, "#FF4A3D", 'class="blink"'))
t(man(150, 3706, "#0B1420", "#16263B")); t('<ellipse cx="172" cy="3724" rx="5" ry="11" fill="#3B2A20"/><circle cx="172" cy="3711" r="5" fill="#3B2A20"/>')
l('<g transform="translate(150 3700)"><g class="bm"><path d="M-5 0L-74 -190Q0 -226 74 -190L5 0Z" fill="url(#rb)"/></g></g>')
for x in range(-290, 690, 40): l(c(x, 3796, 4, "#7FD1FF") + c(x, 3894, 4, "#7FD1FF"))

# ---- the road itself
line = "M" + "L".join(f"{cx(y):.1f} {y}" for y in range(-20, H + 40, 20))
road = ln(line, "#E9EDF1", 98) + ln(line, "#2B3646", 90) + ln(line, "#fff", 4, 'stroke-dasharray="26 22"')
for y in list(range(2560, H - 60, 170)):
    s = 1 if (y // 170) % 2 else -1; x = cx(y) + s * 54
    t(ln(f"M{x:.0f} {y}h{-s * 26}", "#59687A", 5) + c(x, y, 5, "#59687A")); l(c(x - s * 26, y, 62, "url(#pool)"))
for y in range(2660, 2800, 34):
    for x in (202, 252): pass
l(r(204, 2820, 88, 78, "#FFE0A0", 'opacity=".9"'))

DEFS = '<defs><radialGradient id="pool"><stop offset="0" stop-color="#FFE9B8" stop-opacity=".8"/><stop offset="1" stop-color="#FFE9B8" stop-opacity="0"/></radialGradient><radialGradient id="rb" cx=".5" cy="1" r="1"><stop offset="0" stop-color="#FFF6D8" stop-opacity=".95"/><stop offset="1" stop-color="#FFF6D8" stop-opacity="0"/></radialGradient></defs>'
VB = f'viewBox="-300 0 990 {H}" aria-hidden="true"'
BASE = f'<svg {VB}>{DEFS}{"".join(g)}{road}{"".join(top)}</svg>'
LIT = f'<svg {VB}>{"".join(lit)}</svg>'
# truck from above, front of the cab at 0,0, driving down
TRUCK = ('<svg class="tk" viewBox="-60 -190 120 420" aria-hidden="true"><g id="trl"><rect x="-24" y="-164" width="56" height="140" rx="4" fill="#0B1626" opacity=".3"/><rect x="-28" y="-172" width="56" height="140" rx="4" fill="#F6F8FA"/><path d="M-28 -110L28 -76V-36a4 4 0 0 1 -4 4H-24a4 4 0 0 1 -4 -4Z" fill="#FF7A1A" class="brand"/><rect x="-26" y="-176" width="10" height="5" fill="#FF4A3D"/><rect x="16" y="-176" width="10" height="5" fill="#FF4A3D"/><text transform="translate(7 -164) rotate(90)" font-size="17" font-weight="800" class="wt" fill="#0B1626" textLength="124" lengthAdjust="spacingAndGlyphs">HET WERKT MA</text></g>'
         '<g id="cab"><path d="M-20 -2L-56 220H56L20 -2Z" fill="url(#hl)" id="hlb"/><rect x="-22" y="-34" width="52" height="42" rx="8" fill="#0B1626" opacity=".3"/><rect x="-26" y="-42" width="52" height="44" rx="8" fill="#16263B"/><rect x="-20" y="-32" width="40" height="18" rx="4" fill="#24384F"/><path d="M-22 -11H22L19 -1H-19Z" fill="#A9D4EA"/><rect x="-33" y="-14" width="7" height="6" rx="2" fill="#16263B"/><rect x="26" y="-14" width="7" height="6" rx="2" fill="#16263B"/><circle cx="-18" cy="1" r="4" fill="#FFF1C9"/><circle cx="18" cy="1" r="4" fill="#FFF1C9"/></g><defs><linearGradient id="hl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF6D8" stop-opacity=".9"/><stop offset="1" stop-color="#FFF6D8" stop-opacity="0"/></linearGradient></defs></svg>')
