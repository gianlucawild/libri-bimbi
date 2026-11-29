"""Sfondi del libro (viewBox 1000x700) con piccole animazioni SMIL."""

W, H = 1000, 700

DEFS = '''<defs>
  <linearGradient id="gCieloGiorno" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6ec6ff"/><stop offset="1" stop-color="#e3f6ff"/></linearGradient>
  <linearGradient id="gCieloTramonto" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5b4a9e"/><stop offset=".5" stop-color="#f27ea0"/><stop offset="1" stop-color="#ffc56b"/></linearGradient>
  <linearGradient id="gCieloNotte" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d1b45"/><stop offset="1" stop-color="#2c3f7a"/></linearGradient>
  <radialGradient id="gSole"><stop offset="0" stop-color="#fff6b0"/><stop offset=".55" stop-color="#ffd54a"/><stop offset="1" stop-color="#ffd54a" stop-opacity="0"/></radialGradient>
  <radialGradient id="gLuna"><stop offset="0" stop-color="#fffbe0" stop-opacity=".9"/><stop offset="1" stop-color="#fffbe0" stop-opacity="0"/></radialGradient>
  <linearGradient id="gMonti" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9fb4e8"/><stop offset="1" stop-color="#c7d6f5"/></linearGradient>
  <linearGradient id="gVulcano" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8d6e63"/><stop offset="1" stop-color="#5d4037"/></linearGradient>
  <linearGradient id="gCollina1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9be07a"/><stop offset="1" stop-color="#6cc24a"/></linearGradient>
  <linearGradient id="gCollina2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7fd05a"/><stop offset="1" stop-color="#4fa836"/></linearGradient>
  <linearGradient id="gFiume" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#4fb3e8"/><stop offset="1" stop-color="#7fd0f5"/></linearGradient>
  <linearGradient id="gSpine" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffc04d"/><stop offset="1" stop-color="#f08a24"/></linearGradient>
  <radialGradient id="gUovo" cx=".4" cy=".35"><stop offset="0" stop-color="#fffdf3"/><stop offset="1" stop-color="#f1e6c4"/></radialGradient>
</defs>'''


def nuvola(x, y, s, dur, notte=False):
    c = "#fff" if not notte else "#5a6a9e"
    return (f'<g opacity="{.95 if not notte else .5}"><g transform="translate({x} {y}) scale({s})" fill="{c}">'
            '<ellipse cx="0" cy="0" rx="60" ry="26"/><ellipse cx="34" cy="-16" rx="40" ry="28"/><ellipse cx="-30" cy="-8" rx="32" ry="22"/></g>'
            f'<animateTransform attributeName="transform" type="translate" values="0 0;60 0;0 0" dur="{dur}s" repeatCount="indefinite"/></g>')


def sole(x, y):
    raggi = "".join(f'<rect x="-4" y="-96" width="8" height="26" rx="4" fill="#ffd54a" transform="rotate({a})"/>' for a in range(0, 360, 30))
    return (f'<g class="tap" data-say-it="Il sole!" data-say-en="The sun!"><g transform="translate({x} {y})">'
            '<circle r="110" fill="url(#gSole)"/>'
            f'<g>{raggi}<animateTransform attributeName="transform" type="rotate" values="0;360" dur="40s" repeatCount="indefinite"/></g>'
            '<circle r="54" fill="#ffd54a"/><circle r="44" fill="#ffe27a"/>'
            '<circle cx="-16" cy="-6" r="5" fill="#c77d00"/><circle cx="16" cy="-6" r="5" fill="#c77d00"/>'
            '<path d="M-16 12 q16 14 32 0" stroke="#c77d00" stroke-width="4" fill="none" stroke-linecap="round"/></g></g>')


def vulcano(x, y, s=1.0, fumo=True, tramonto=False):
    sbuffi = ""
    if fumo:
        for i, d in enumerate([0, 2, 4]):
            sbuffi += (f'<circle cx="0" cy="-150" r="18" fill="#e8e8e8" opacity="0">'
                       f'<animate attributeName="cy" values="-150;-290" dur="6s" begin="{d}s" repeatCount="indefinite"/>'
                       f'<animate attributeName="r" values="14;46" dur="6s" begin="{d}s" repeatCount="indefinite"/>'
                       f'<animate attributeName="opacity" values="0;.85;0" dur="6s" begin="{d}s" repeatCount="indefinite"/>'
                       f'<animate attributeName="cx" values="0;{30 - i * 20}" dur="6s" begin="{d}s" repeatCount="indefinite"/></circle>')
    lava = '<path d="M-26 -148 q10 30 -4 60 q14 -10 20 -40 q6 26 18 30 q-8 -30 -8 -50 Z" fill="#ff7043"/>'
    return (f'<g transform="translate({x} {y}) scale({s})">{sbuffi}'
            '<path d="M-220 0 L-40 -150 L40 -150 L220 0 Z" fill="url(#gVulcano)"/>'
            '<path d="M-40 -150 L40 -150 L30 -138 L-30 -138 Z" fill="#3e2723"/>'
            f'{lava}</g>')


def palma(x, y, s=1.0, flip=False):
    sx = -s if flip else s
    foglie = "".join(f'<path d="M0 0 Q{dx * .5} {dy - 30} {dx} {dy}" stroke="#2e8b3a" stroke-width="18" fill="none" stroke-linecap="round"/>'
                     for dx, dy in [(-90, 20), (-70, -40), (0, -60), (70, -40), (90, 20)])
    return (f'<g transform="translate({x} {y}) scale({sx} {s})">'
            '<path d="M0 0 Q20 -120 -10 -260" stroke="#8d5a2b" stroke-width="22" fill="none" stroke-linecap="round"/>'
            '<path d="M2 -40 h14 M6 -90 h14 M4 -140 h14 M-2 -190 h14" stroke="#6d4320" stroke-width="4" stroke-linecap="round"/>'
            f'<g transform="translate(-10 -260)">{foglie}'
            '<animateTransform attributeName="transform" type="rotate" values="-3 -10 -260;3 -10 -260;-3 -10 -260" dur="5s" additive="sum" repeatCount="indefinite"/>'
            '<circle cx="-8" cy="8" r="10" fill="#7b4a1e"/><circle cx="10" cy="10" r="10" fill="#7b4a1e"/></g></g>')


def felce(x, y, s=1.0, col="#3f9a2e"):
    return (f'<g transform="translate({x} {y}) scale({s})" fill="none" stroke="{col}" stroke-width="8" stroke-linecap="round">'
            '<path d="M0 0 Q-10 -50 -50 -80"/><path d="M0 0 Q0 -60 10 -100"/><path d="M0 0 Q20 -40 60 -70"/></g>')


def fiori(punti):
    out = ""
    for i, (x, y) in enumerate(punti):
        c = ["#ff6fa8", "#ffd54a", "#ffffff", "#ff8a65"][i % 4]
        out += (f'<g transform="translate({x} {y})">' + "".join(
            f'<circle cx="{dx}" cy="{dy}" r="6" fill="{c}"/>' for dx, dy in [(0, -7), (7, 0), (0, 7), (-7, 0)])
                + '<circle r="4" fill="#f39c12"/></g>')
    return out


def stelle(punti):
    out = ""
    for i, (x, y) in enumerate(punti):
        out += (f'<circle cx="{x}" cy="{y}" r="{2.5 + (i % 3)}" fill="#fff8c4">'
                f'<animate attributeName="opacity" values="1;.25;1" dur="{2 + (i % 4) * .7}s" begin="{(i % 5) * .4}s" repeatCount="indefinite"/></circle>')
    return out


def lucciole(punti):
    out = ""
    for i, (x, y) in enumerate(punti):
        out += (f'<circle cx="{x}" cy="{y}" r="4" fill="#fff59d">'
                f'<animate attributeName="opacity" values="0;1;0" dur="{2.5 + i % 3}s" begin="{i * .6}s" repeatCount="indefinite"/>'
                f'<animate attributeName="cy" values="{y};{y - 20};{y}" dur="{4 + i % 3}s" repeatCount="indefinite"/></circle>')
    return out


def luna(x, y):
    return (f'<g class="tap" data-say-it="La luna!" data-say-en="The moon!"><g transform="translate({x} {y})">'
            '<circle r="110" fill="url(#gLuna)" opacity=".5"/>'
            '<circle r="56" fill="#fdf3b5"/><circle cx="26" cy="-16" r="52" fill="#16275a"/>'
            '<circle cx="-30" cy="10" r="6" fill="#eadf9a"/><circle cx="-14" cy="34" r="4" fill="#eadf9a"/></g></g>')


def scena(tipo="giorno", primo_piano="", extra_dietro="", fiume=False, vulc=(760, 400), palme=True):
    if tipo == "notte":
        cielo = ('<rect width="1000" height="700" fill="url(#gCieloNotte)"/>'
                 + stelle([(60, 50), (150, 130), (260, 40), (340, 110), (450, 60), (520, 150), (600, 40), (880, 260),
                           (930, 60), (230, 220), (410, 230), (700, 170), (90, 280), (980, 180)])
                 + luna(840, 120) + nuvola(260, 170, .8, 30, True))
        monti = '<path d="M0 420 L120 300 L240 400 L380 280 L520 420 Z" fill="#26386e"/>'
        coll1, coll2 = "#2f6b45", "#245a38"
        vul = vulcano(vulc[0], vulc[1], 1.0, fumo=False).replace("url(#gVulcano)", "#3b2b4a")
    elif tipo == "tramonto":
        cielo = ('<rect width="1000" height="700" fill="url(#gCieloTramonto)"/>'
                 f'<circle cx="{vulc[0] - 20}" cy="{vulc[1] - 170}" r="70" fill="#ffd27a"/>'
                 + nuvola(200, 120, .9, 26) .replace('fill="#fff"', 'fill="#ffd1dc"') + nuvola(520, 90, .7, 34).replace('fill="#fff"', 'fill="#ffd1dc"'))
        monti = '<path d="M0 420 L120 300 L240 400 L380 280 L520 420 Z" fill="#8d7bc0"/>'
        coll1, coll2 = "#7aa85a", "#5f8f45"
        vul = vulcano(vulc[0], vulc[1], 1.0, fumo=True).replace("url(#gVulcano)", "#6d4c5e")
    else:
        cielo = ('<rect width="1000" height="700" fill="url(#gCieloGiorno)"/>'
                 + sole(120, 110) + nuvola(330, 110, 1.0, 22) + nuvola(620, 70, .8, 30) + nuvola(900, 150, .7, 26))
        monti = '<path d="M0 420 L120 300 L240 400 L380 280 L520 420 Z" fill="url(#gMonti)"/>'
        coll1, coll2 = "url(#gCollina1)", "url(#gCollina2)"
        vul = vulcano(vulc[0], vulc[1], 1.0)

    colline = (f'<path d="M0 470 Q180 380 380 440 T760 420 T1000 430 L1000 700 L0 700 Z" fill="{coll1}"/>')
    acqua = ""
    if fiume:
        acqua = ('<path d="M560 430 C540 500 700 520 680 600 C670 650 760 680 800 700 L1000 700 L1000 600 C900 620 860 560 880 500 C890 460 760 440 760 430 Z" fill="url(#gFiume)"/>'
                 + "".join(f'<path d="M{x} {y} q15 -6 30 0" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round" opacity=".8">'
                           f'<animate attributeName="opacity" values=".2;.9;.2" dur="2.4s" begin="{i * .5}s" repeatCount="indefinite"/></path>'
                           for i, (x, y) in enumerate([(700, 520), (760, 590), (860, 650), (820, 560), (920, 680)])))
    prato = f'<path d="M0 560 Q250 520 500 555 T1000 545 L1000 700 L0 700 Z" fill="{coll2}"/>'
    deco = ""
    if tipo == "giorno":
        deco = fiori([(60, 640), (140, 600), (300, 660), (470, 620), (620, 670), (900, 630), (960, 690), (380, 690)])
    if tipo == "notte":
        deco = lucciole([(120, 560), (300, 600), (520, 540), (700, 600), (880, 560), (950, 620)])
    piante = ""
    if palme:
        piante = palma(40, 560, .9) + palma(960, 570, .8, True) + felce(110, 640, .9) + felce(900, 660, .8)
        if tipo == "notte":
            piante = piante.replace("#2e8b3a", "#1d4d2a").replace("#3f9a2e", "#1d4d2a").replace("#8d5a2b", "#4a3222")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">{DEFS}{cielo}{monti}{vul}{extra_dietro}'
            f'{colline}{acqua}{prato}{piante}{deco}{primo_piano}</svg>')
