"""Draws the illustrated world (SVG): polder -> warehouse -> building site -> office -> airport.
Everything stands on y=780, the road runs from 800 to 900. World runs from x=-600 to x=7400."""
import random
random.seed(7)


def r(x, y, w, h, f, e=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" {e}/>'


def p(d, f, e=""):
    return f'<path d="{d}" fill="{f}" {e}/>'


def c(x, y, rad, f, e=""):
    return f'<circle cx="{x}" cy="{y}" r="{rad}" fill="{f}" {e}/>'


def line(d, s, w, e=""):
    return f'<path d="{d}" fill="none" stroke="{s}" stroke-width="{w}" {e}/>'


def person(x, y, vest="#FF7A1A", hat="#FFD23F", trousers="#22324A", arm=""):
    return (f'<g transform="translate({x} {y})">'
            + line("M-6 -28 L-8 0 M6 -28 L8 0", trousers, 9, 'stroke-linecap="round"')
            + p("M-13 -60 Q0 -68 13 -60 L11 -26 L-11 -26Z", vest)
            + r(-12, -44, 24, 5, "#FFF3C9")
            + (line(arm, vest, 8, 'stroke-linecap="round"') if arm else line("M-12 -56 L-17 -34 M12 -56 L17 -34", vest, 8, 'stroke-linecap="round"'))
            + c(0, -74, 9, "#C98B62") + p("M-11 -76 Q0 -94 11 -76 L14 -74 L-11 -74Z", hat) + '</g>')


def tree(x, h, f="#3E7A57"):
    return r(x - 3, 780 - h * .35, 6, h * .35, "#5B4634") + f'<ellipse cx="{x}" cy="{780 - h * .62}" rx="{h * .2}" ry="{h * .4}" fill="{f}"/>'


mid, lit = [], []
m, l = mid.append, lit.append

# ground and road
m(r(-600, 762, 1960, 40, "#6C9E5E")); m(r(1360, 768, 6040, 34, "#A9B3BD")); m(r(2420, 764, 420, 38, "#6C9E5E"))
m(r(-600, 800, 8000, 100, "#2B3646")); m(r(-600, 800, 8000, 5, "#D9DEE4"))
m('<path d="M-600 850H7400" stroke="#E9EDF1" stroke-width="5" stroke-dasharray="60 50"/>')

# polder: windmill, farm, canal, cows, poplars
for x, h in [(-420, 150), (-350, 170), (-280, 155), (120, 150), (180, 175), (240, 160), (1180, 160), (1240, 180), (1300, 150)]:
    m(tree(x, h))
m(r(300, 768, 420, 12, "#7FC0DD"))
m(p("M828 780 L846 660 H894 L912 780Z", "#7A4B35")); m(p("M842 662 Q870 622 898 662Z", "#2F3B47")); m(r(860, 742, 20, 38, "#2F3B47")); m(r(818, 712, 104, 7, "#F1EDE2"))
sail = "".join(f'<g transform="rotate({a})"><path d="M0 0V-92" stroke="#F1EDE2" stroke-width="4"/><path d="M3 -22h16v-68h-16z" fill="#F1EDE2" opacity=".9"/><path d="M3 -39h16M3 -56h16M3 -73h16" stroke="#7A4B35" stroke-width="2"/></g>' for a in (0, 90, 180, 270))
m(f'<g transform="translate(870 654)"><g class="spin">{sail}</g><circle r="6" fill="#2F3B47"/></g>')
m(r(1010, 722, 110, 58, "#C6553C")); m(p("M998 724 L1032 672 H1098 L1132 724Z", "#3A4553")); m(r(1052, 742, 26, 38, "#F1EDE2"))
l(r(1022, 740, 18, 18, "#FFD98A")); l(r(1090, 740, 18, 18, "#FFD98A"))
for x in (420, 520, 640):
    m(r(x, 742, 38, 17, "#F7F5EF", 'rx="6"') + r(x + 9, 742, 12, 9, "#26313F") + r(x + 34, 737, 13, 11, "#26313F", 'rx="3"') + r(x + 5, 757, 4, 11, "#26313F") + r(x + 28, 757, 4, 11, "#26313F"))

# transport: distribution centre
m(r(1480, 560, 860, 220, "#E8ECF0")); m(r(1480, 560, 860, 26, "#FF7A1A", 'class="brand"')); m(r(1480, 586, 860, 6, "#C3CBD3"))
for x in range(1500, 2340, 28):
    m(f'<path d="M{x} 592V780" stroke="#D6DCE2" stroke-width="2"/>')
m('<text x="1512" y="648" font-size="44" font-weight="800" class="wt" fill="#0E1A2B">HET WERKT MA</text>')
for i, x in enumerate(range(1510, 2320, 116)):
    m(r(x, 682, 86, 98, "#3A4656")); m(r(x + 6, 688, 74, 92, "#F6F8FA" if i % 3 else "#55647A"))
    if i % 3:
        m("".join(f'<path d="M{x + 6} {y}h74" stroke="#D3D9E0" stroke-width="2"/>' for y in range(706, 780, 18)))
    m(f'<text x="{x + 43}" y="674" text-anchor="middle" font-size="16" font-weight="700" class="wt" fill="#5A6675">{i + 1:02d}</text>')
    l(r(x + 34, 658, 0, 0, "#fff")); l(p(f"M{x + 30} 654h26l34 128h-94z", "url(#cone)"))
# pallets, forklift, workers
for x, n in [(1880, 3), (1936, 2), (2170, 3)]:
    for k in range(n):
        m(r(x, 756 - k * 26, 48, 22, "#C99257" if k % 2 else "#D9A76B")); m(r(x + 19, 756 - k * 26, 9, 22, "#A87440"))
m('<g class="fork"><path d="M2012 774V690h7v84z" fill="#26313F"/><path d="M1978 766h38v7h-38z" fill="#26313F"/><path d="M1976 732h40v30h-40z" fill="#D9A76B"/><path d="M2020 732h62q8 0 8 10v26h-70z" fill="#FFC233"/><path d="M2028 732l6-44h40l8 44" fill="none" stroke="#26313F" stroke-width="6"/><circle cx="2036" cy="770" r="11" fill="#1A2330"/><circle cx="2078" cy="770" r="11" fill="#1A2330"/><circle cx="2054" cy="708" r="8" fill="#C98B62"/><path d="M2044 716h20l3 18h-24z" fill="#FF7A1A"/></g>')
m(person(1826, 780, arm="M-12 -56 L-20 -36 M12 -56 L28 -66"))

# construction: concrete frame, scaffold, tower crane, excavator
for fl in range(5):
    y = 780 - fl * 74
    if fl:
        m(r(2990, y - 6, 300, 14, "#B7C0C9"))
    if fl < 4:
        for x in range(3000, 3290, 70):
            m(r(x, y - 68, 12, 70, "#CBD2D9"))
m(r(3000, 640, 128, 66, "#C6553C")); m(r(3082, 714, 128, 66, "#C6553C"))
for y in range(650, 706, 14): m(f'<path d="M3000 {y}h128" stroke="#A9442E" stroke-width="2"/>')
for y in range(724, 780, 14): m(f'<path d="M3082 {y}h128" stroke="#A9442E" stroke-width="2"/>')
m(line("M2962 780V470M2986 780V470M2952 706h44M2952 632h44M2952 558h44M2962 780L2986 706M2986 706L2962 632M2962 632L2986 558", "#FFC233", 5))
for x in range(3004, 3290, 40): m(line(f"M{x} 478V440", "#59687A", 4))
m(person(3060, 478, "#FFC233", "#fff")); m(person(3170, 552, arm="M-12 -56 L-30 -62 M12 -56 L30 -50")); m(person(3254, 780, "#FFC233", "#FF7A1A"))
mast = "".join(f"M3368 {y}L3398 {y - 30}M3398 {y}L3368 {y - 30}" for y in range(780, 330, -30))
m(line("M3368 780V306M3398 780V306" + mast, "#FF7A1A", 5, 'class="brands"')); m(r(3346, 766, 74, 16, "#8A96A3"))
jib = "".join(f"M{x} 322L{x + 20} 300L{x + 40} 322" for x in range(3040, 3360, 40))
m(line("M3040 322H3520M3060 300H3368" + jib + "M3383 256L3100 300M3383 256L3500 322", "#FF7A1A", 5, 'class="brands"')); m(p("M3368 306L3383 250L3398 306Z", "#FF7A1A", 'class="brand"'))
m(r(3470, 324, 48, 40, "#59687A")); m(r(3400, 318, 34, 36, "#EAF2F8", 'stroke="#59687A" stroke-width="4"'))
m('<g class="swing" style="transform-origin:3110px 322px"><path d="M3110 322V404" stroke="#26313F" stroke-width="3"/><path d="M3110 404L3076 424M3110 404L3144 424" stroke="#26313F" stroke-width="3"/><rect x="3066" y="424" width="88" height="14" fill="#8A96A3"/></g>')
m('<g transform="translate(3560 780)"><rect x="0" y="-18" width="110" height="18" rx="9" fill="#1A2330"/><path d="M14 -20h84v-34h-30l-10 -34h-36v68z" fill="#FFC233"/><path d="M30 -52v-26h22l8 26z" fill="#CFE6F2"/><g class="dig" style="transform-origin:86px -50px"><path d="M86 -50L138 -112L186 -70" fill="none" stroke="#FFC233" stroke-width="13" stroke-linejoin="round"/><path d="M172 -76l34 6l-6 34q-24 2 -34 -18z" fill="#26313F"/></g></g>')
m(p("M3730 780q40 -46 96 0z", "#9B7B58"))
l(c(3383, 246, 6, "#FF4A3D", 'class="blink"')); l(c(3042, 316, 5, "#FF4A3D", 'class="blink"'))
for x in (3040, 3180): l(p(f"M{x} 640l60 140h-130z", "url(#cone)"))

# canal houses
x = 3930
for w, h, f in [(64, 190, "#7A4B35"), (58, 214, "#2F4A5E"), (66, 178, "#B4523B"), (60, 204, "#D9CDB4"), (64, 188, "#4B5B45")]:
    y = 780 - h
    m(r(x, y, w, h, f)); m(p(f"M{x} {y}h{w * .2}v-14h{w * .15}v-14h{w * .3}v14h{w * .15}v14h{w * .2}z", f)); m(r(x, y, w, 4, "#F1EDE2"))
    for yy in range(int(y) + 20, 716, 42):
        for k in (0.16, 0.58):
            m(r(x + w * k, yy, w * .26, 26, "#DCE8EF"))
            if random.random() < .6: l(r(x + w * k, yy, w * .26, 26, "#FFD98A"))
    m(r(x + w * .36, 738, w * .28, 42, "#1F2A37")); x += w

# cleaning: glass office, cradle with window cleaner
m(r(4540, 290, 330, 490, "#22415E")); m(r(4870, 470, 210, 310, "#34597A")); m(r(4530, 280, 350, 14, "#14283C"))
for yy in range(306, 700, 43):
    for xx in range(4554, 4850, 52):
        m(r(xx, yy, 44, 34, "#8FC3E0")); m(p(f"M{xx} {yy}h20l-14 34h-6z", "#B9DDF0"))
        if random.random() < .5: l(r(xx, yy, 44, 34, random.choice(["#FFD98A", "#FFE7B5", "#FFC96B"])))
for yy in range(486, 700, 43):
    for xx in range(4884, 5060, 48):
        m(r(xx, yy, 40, 34, "#A5CFE6"))
        if random.random() < .45: l(r(xx, yy, 40, 34, "#FFE0A0"))
m(r(4640, 706, 130, 74, "#CFE6F2")); m(line("M4705 706V780", "#14283C", 4)); l(r(4640, 706, 130, 74, "#FFE0A0"))
m('<g class="cradle"><path d="M4584 -300V-6M4716 -300V-6" stroke="#0E1A2B" stroke-width="3"/>'
  + person(4622, 32, "#FF7A1A", "#fff", arm="M-12 -56 L-22 -34 M12 -56 L30 -78") + '<path d="M4640 -56h30v5h-30z" fill="#26313F"/>'
  + person(4688, 32, "#2BA8A0", "#fff", arm="M-12 -56 L-28 -70 M12 -56 L18 -34")
  + '<path d="M4576 -6h148v40h-148z" fill="#FFC233"/><path d="M4576 8h148" stroke="#0E1A2B" stroke-width="3"/></g>')
m('<g class="fork"><rect x="4950" y="744" width="60" height="28" rx="8" fill="#2BA8A0"/><path d="M4950 748L4924 700" stroke="#26313F" stroke-width="6"/><circle cx="4964" cy="773" r="8" fill="#1A2330"/><circle cx="4998" cy="773" r="8" fill="#1A2330"/><path d="M5002 772h22v8h-26z" fill="#DDE4EA"/></g>'); m(person(4906, 780, "#2BA8A0", "#22324A", arm="M-12 -56 L-6 -40 M12 -56 L20 -74"))
for x, h in [(4390, 130), (4460, 150), (5140, 150), (5210, 170), (5280, 140)]: m(tree(x, h, "#356B50"))

# security: terminal, plane, control tower, fence, guard
m(p("M5480 780V676Q5760 600 6060 676V780Z", "#C9D3DC")); m(p("M5462 680Q5760 592 6078 680L6078 666Q5760 574 5462 666Z", "#F6F8FA"))
for x in range(5500, 6040, 45):
    m(r(x, 694, 38, 68, "#6FA6C6")); l(r(x, 694, 38, 68, "#FFE0A0", 'opacity=".85"'))
m('<text x="5770" y="668" text-anchor="middle" font-size="22" font-weight="700" class="wt" fill="#0E1A2B">VERTREK · DEPARTURES</text>')
m(p("M6212 780L6222 440H6268L6278 780Z", "#E1E7EC")); m(p("M6172 440H6318L6300 388H6190Z", "#B9C5CF")); m(p("M6180 388H6310L6322 336H6168Z", "#2E5876")); m(r(6162, 322, 166, 16, "#F6F8FA")); m(line("M6245 322V262", "#59687A", 5))
l(p("M6180 388H6310L6322 336H6168Z", "#FFD98A", 'opacity=".9"')); l(c(6245, 260, 7, "#FF4A3D", 'class="blink"'))
m('<g transform="translate(6430 700)"><path d="M0 40Q-30 10 40 0H330Q400 4 420 30Q400 52 330 54H60Q20 54 0 40Z" fill="#F6F8FA"/><path d="M20 6L-22 -92H22L86 0Z" fill="#FF7A1A" class="brand"/><path d="M150 36L70 86H120L250 40Z" fill="#B9C5CF"/><path d="M376 14h26l12 10h-42z" fill="#2E5876"/><path d="M90 20h260" stroke="#2E5876" stroke-width="7" stroke-dasharray="9 11"/><path d="M120 54v24M330 54v24" stroke="#59687A" stroke-width="5"/></g>')
m('<g opacity=".75">' + "".join(line(f"M{x} 780V706l12 -12", "#59687A", 4) for x in range(5960, 6960, 84)) + line("M5960 716H6900M5960 746H6900", "#59687A", 2) + "</g>")
m(person(6096, 784, "#16263B", "#0B1420", "#0B1420", arm="M-12 -56 L-17 -34 M12 -56 L30 -46")); m(r(6122, 734, 18, 7, "#0B1420"))
m('<path d="M6028 784q2 -26 22 -28l18 -2l8 -14l8 14l8 4l-2 8l-12 2l-2 16h-6v-12h-24v12h-8z" fill="#3B2A20"/>')
l('<g class="beam" style="transform-origin:6140px 738px"><path d="M6140 734L6460 650V800L6140 742Z" fill="url(#beam)"/></g>')
for x in range(5100, 7300, 70): l(c(x, 797, 3.5, "#7FD1FF"))

# street lamps
for x in list(range(1390, 2900, 380)) + list(range(3860, 7300, 400)):
    m(line(f"M{x} 800V640q0 -14 14 -14h34", "#59687A", 5)); l(p(f"M{x + 34} 628h20l70 172h-160z", "url(#cone)")); l(r(x + 30, 624, 26, 5, "#FFF1C9"))

DEFS = ('<defs><linearGradient id="cone" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE3A6" stop-opacity=".75"/><stop offset="1" stop-color="#FFE3A6" stop-opacity="0"/></linearGradient>'
        '<linearGradient id="beam" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFF6D8" stop-opacity=".95"/><stop offset="1" stop-color="#FFF6D8" stop-opacity="0"/></linearGradient></defs>')

# far skyline
far = [p("M-600 790V700Q-300 676 0 700T700 690T1400 704T2200 692T3000 700T3600 694V790Z", "#8FB3A6")]
for x, h in [(-200, 300), (60, 340), (360, 310), (1240, 330)]:
    y = 700 - h * .62
    blade = "".join(f'<path d="M0 0L5 -26L0 -92L-5 -26Z" fill="#EEF3F6" transform="rotate({a})"/>' for a in (0, 120, 240))
    far.append(p(f"M{x - 4} 720L{x - 2} {y}h4L{x + 4} 720Z", "#EEF3F6") + f'<g transform="translate({x} {y})"><g class="spin slow">{blade}</g></g>')
x = 700
while x < 3000:
    w, h = random.randint(36, 84), random.randint(50, 190)
    if random.random() < .72: far.append(r(x, 710 - h, w, h + 20, random.choice(["#8AA6BC", "#9AB4C7", "#7E9BB2"])))
    x += w + random.randint(0, 30)
far.append(p("M1040 716V560l14 -70l14 70v156z", "#7391A8")); far.append(p("M2000 716V540l16 -84l16 84v176z", "#7391A8"))

TRUCK = '''<g id="truck"><g class="bob">
<rect x="0" y="-168" width="300" height="136" rx="6" fill="#F6F8FA"/><path d="M0 -92L300 -132V-38a6 6 0 0 1 -6 6H6a6 6 0 0 1 -6 -6Z" fill="#FF7A1A" class="brand"/>
<text x="16" y="-116" font-size="33" font-weight="800" class="wt" fill="#0E1A2B" textLength="250" lengthAdjust="spacingAndGlyphs">HET WERKT MA</text>
<rect x="0" y="-34" width="330" height="10" fill="#1A2330"/><rect x="300" y="-120" width="12" height="90" fill="#1A2330"/>
<path d="M312 -26V-140q0 -10 10 -10h52q12 0 18 14l20 52q4 8 4 18v40z" fill="#0E1A2B"/><path d="M350 -88V-134h22q8 0 11 8l15 38z" fill="#A9D4EA"/><path d="M318 -150q4 -18 24 -18h22l10 18z" fill="#0E1A2B"/>
<rect x="404" y="-56" width="12" height="14" rx="3" fill="#FFF1C9"/><rect x="398" y="-32" width="22" height="10" rx="3" fill="#8A96A3"/><path d="M326 -76h16" stroke="#FF7A1A" stroke-width="4" class="brands"/><circle cx="372" cy="-104" r="9" fill="#C98B62"/><path d="M360 -88q12 -14 24 0z" fill="#FF7A1A"/></g>
WHEELS</g>'''
wheel = '<g transform="translate({} -19)"><g class="wheel"><circle r="20" fill="#11181F"/><circle r="10" fill="#C3CBD3"/><path d="M-9 0H9M0 -9V9" stroke="#5A6675" stroke-width="3"/></g></g>'
TRUCK = TRUCK.replace("WHEELS", "".join(wheel.format(x) for x in (40, 88, 136, 336, 384)))
MID, LIGHTS, FAR = "".join(mid), "".join(lit), "".join(far)
