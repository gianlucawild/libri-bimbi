"""Personaggi e scenari invernali per 'Adam, Dino e la stella di Natale'."""
from personaggi import occhio, bocca, SHADOW, dino, adam
from scene import DEFS, stelle, luna, nuvola

W, H = 1000, 700

DEFS_NEVE = DEFS.replace('</defs>', '''
  <linearGradient id="gCieloNeve" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9ec9ef"/><stop offset="1" stop-color="#e8f3fc"/></linearGradient>
  <linearGradient id="gCieloNotteNeve" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#101d4a"/><stop offset="1" stop-color="#3a4f8f"/></linearGradient>
  <linearGradient id="gNeve1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#dbe9f7"/></linearGradient>
  <linearGradient id="gNeve2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f4f9ff"/><stop offset="1" stop-color="#c9dcf0"/></linearGradient>
  <radialGradient id="gStella"><stop offset="0" stop-color="#fff7c2"/><stop offset=".5" stop-color="#ffe066" stop-opacity=".6"/><stop offset="1" stop-color="#ffe066" stop-opacity="0"/></radialGradient>
  <radialGradient id="gCalda"><stop offset="0" stop-color="#fff2b3" stop-opacity=".55"/><stop offset="1" stop-color="#fff2b3" stop-opacity="0"/></radialGradient>
</defs>''')


def _aggiungi(gruppo, extra):
    """Inserisce elementi in fondo al <g> di un personaggio."""
    i = gruppo.rfind('</g>')
    return gruppo[:i] + extra + gruppo[i:]


def adam_inverno(posa="saluta", **kw):
    cappello = ('<path d="M-46 -214 Q-44 -262 0 -262 Q44 -262 46 -214 Z" fill="#e53935"/>'
                '<rect x="-48" y="-222" width="96" height="16" rx="8" fill="#fff"/>'
                '<circle cx="0" cy="-266" r="13" fill="#fff"/>')
    sciarpa = ('<path d="M-30 -156 q30 14 60 0 l4 14 q-34 16 -68 0 Z" fill="#43a047"/>'
               '<rect x="12" y="-146" width="16" height="44" rx="6" fill="#43a047"/>'
               '<path d="M14 -104 h12" stroke="#fff" stroke-width="3"/>')
    return _aggiungi(adam(posa, **kw), sciarpa + cappello)


def dino_inverno(**kw):
    cappello = ('<g transform="translate(70 -196) rotate(-12)">'
                '<path d="M-44 6 Q-20 -60 40 -50 Q20 -30 30 6 Z" fill="#e53935"/>'
                '<rect x="-50" y="-4" width="92" height="18" rx="9" fill="#fff"/>'
                '<circle cx="42" cy="-52" r="12" fill="#fff"/></g>')
    sciarpa = ('<path d="M36 -116 q30 16 60 4 l4 16 q-34 16 -66 -2 Z" fill="#1e88e5"/>'
               '<rect x="40" y="-104" width="16" height="46" rx="6" fill="#1e88e5" transform="rotate(10 48 -104)"/>')
    return _aggiungi(dino(**kw), sciarpa + cappello)


def coniglio():
    c = "#f5f5f5"
    return f'''<g>
  {SHADOW.format(cx=0, rx=50, ry=8)}
  <circle cx="-38" cy="-40" r="16" fill="#fff"/>
  <ellipse cx="0" cy="-44" rx="42" ry="44" fill="{c}"/>
  <ellipse cx="0" cy="-30" rx="26" ry="24" fill="#fff"/>
  <g><animateTransform attributeName="transform" type="rotate" values="0 0 -120;-6 0 -120;0 0 -120" dur="2.5s" repeatCount="indefinite"/>
  <ellipse cx="-14" cy="-170" rx="14" ry="44" fill="{c}"/><ellipse cx="-14" cy="-168" rx="7" ry="32" fill="#ffb3c6"/>
  <ellipse cx="16" cy="-172" rx="14" ry="44" fill="{c}" transform="rotate(14 16 -172)"/><ellipse cx="16" cy="-170" rx="7" ry="32" fill="#ffb3c6" transform="rotate(14 16 -170)"/></g>
  <circle cx="0" cy="-110" r="36" fill="{c}"/>
  {occhio(-13, -116, 8, c, False, .5, (1, 1))}{occhio(13, -116, 8, c, False, .5, (1, 1))}
  <ellipse cx="0" cy="-100" rx="6" ry="4" fill="#ff8fab"/>
  <path d="M-8 -92 q8 6 16 0" stroke="#7a5a5a" stroke-width="3" fill="none" stroke-linecap="round"/>
  <rect x="-6" y="-92" width="12" height="9" rx="2" fill="#fff" stroke="#ddd"/>
  <circle cx="-24" cy="-100" r="6" fill="#ffb3c6" opacity=".6"/><circle cx="24" cy="-100" r="6" fill="#ffb3c6" opacity=".6"/>
  <ellipse cx="-18" cy="-2" rx="16" ry="8" fill="#fff"/><ellipse cx="18" cy="-2" rx="16" ry="8" fill="#fff"/>
</g>'''


def carota(x, y, s=1.0, r=0):
    return (f'<g transform="translate({x} {y}) rotate({r}) scale({s})">'
            '<path d="M0 0 L-12 -60 Q0 -70 12 -60 Z" fill="#ff8a1f"/>'
            '<path d="M-6 -20 h8 M-8 -38 h10" stroke="#d46a00" stroke-width="3"/>'
            '<path d="M0 -64 l-10 -20 M0 -64 l0 -24 M0 -64 l10 -20" stroke="#43a047" stroke-width="6" stroke-linecap="round"/></g>')


def orso(sveglio=False):
    c, sc = "#8d5a3b", "#6d4128"
    occhi = (occhio(-16, -138, 8, c, False, 1.1, (1, 1)) + occhio(16, -138, 8, c, False, 1.1, (1, 1))) if sveglio else (
        occhio(-16, -138, 8, c, True) + occhio(16, -138, 8, c, True))
    zzz = "" if sveglio else ('<g font-family="Arial Black,Arial" font-weight="900" fill="#5b7db8">'
                              '<text x="50" y="-190" font-size="26">z<animate attributeName="opacity" values="0;1;0" dur="2s" repeatCount="indefinite"/></text>'
                              '<text x="70" y="-216" font-size="34">Z<animate attributeName="opacity" values="0;1;0" dur="2s" begin=".6s" repeatCount="indefinite"/></text></g>')
    return f'''<g>
  {SHADOW.format(cx=0, rx=90, ry=12)}
  <ellipse cx="0" cy="-70" rx="78" ry="74" fill="{c}"/>
  <ellipse cx="0" cy="-56" rx="50" ry="48" fill="#c89670"/>
  <ellipse cx="-44" cy="-6" rx="30" ry="18" fill="{sc}"/><ellipse cx="44" cy="-6" rx="30" ry="18" fill="{sc}"/>
  <circle cx="-48" cy="-182" r="20" fill="{c}"/><circle cx="48" cy="-182" r="20" fill="{c}"/>
  <circle cx="-48" cy="-182" r="10" fill="#c89670"/><circle cx="48" cy="-182" r="10" fill="#c89670"/>
  <circle cx="0" cy="-140" r="56" fill="{c}"/>
  <ellipse cx="0" cy="-118" rx="26" ry="20" fill="#d9ac86"/>
  <ellipse cx="0" cy="-128" rx="10" ry="7" fill="#3b2418"/>
  {occhi}
  {bocca(-8, -112, 16, "sorriso" if sveglio else "o")}
  {zzz}
</g>'''


def renna():
    c, sc = "#a5714a", "#7d5133"
    corna = ('<path d="M-10 -196 q-10 -40 -40 -60 M-30 -230 q-20 -6 -30 4 M-10 -196 q-30 -10 -44 -30"'
             ' stroke="#6d4128" stroke-width="9" fill="none" stroke-linecap="round"/>'
             '<path d="M30 -196 q10 -40 40 -60 M50 -230 q20 -6 30 4 M30 -196 q30 -10 44 -30"'
             ' stroke="#6d4128" stroke-width="9" fill="none" stroke-linecap="round"/>')
    return f'''<g>
  {SHADOW.format(cx=-20, rx=110, ry=12)}
  <rect x="-100" y="-80" width="18" height="80" rx="8" fill="{sc}"/><rect x="20" y="-80" width="18" height="80" rx="8" fill="{sc}"/>
  <ellipse cx="-30" cy="-100" rx="90" ry="46" fill="{c}"/>
  <ellipse cx="-30" cy="-84" rx="60" ry="22" fill="#e8cfb4"/>
  <circle cx="-118" cy="-120" r="12" fill="#f3e3d0"/>
  <rect x="-70" y="-74" width="18" height="76" rx="8" fill="{c}"/><rect x="40" y="-74" width="18" height="76" rx="8" fill="{c}"/>
  <path d="M30 -120 Q40 -160 20 -180" stroke="{c}" stroke-width="36" fill="none" stroke-linecap="round"/>
  {corna}
  <ellipse cx="20" cy="-176" rx="34" ry="30" fill="{c}"/>
  <ellipse cx="44" cy="-164" rx="24" ry="18" fill="#c99b72"/>
  <ellipse cx="62" cy="-166" rx="9" ry="7" fill="#3b2418"/>
  <ellipse cx="-12" cy="-190" rx="14" ry="8" fill="{c}" transform="rotate(-30 -12 -190)"/>
  {occhio(22, -186, 9, c, False, 1.6)}
  {bocca(38, -156, 18, "sorriso")}
  <path d="M-4 -150 q34 14 60 0" stroke="#e53935" stroke-width="8" fill="none"/>
  <circle cx="26" cy="-140" r="8" fill="#ffd54a" stroke="#c9a000" stroke-width="2"/>
</g>'''


def babbo_natale(con_stella=False):
    pelle = "#f6cfae"
    stella_svg = ('<g transform="translate(78 -190)"><circle r="40" fill="url(#gStella)"/>'
                  f'{stella_poly(0, 0, 26)}</g>') if con_stella else ""
    return f'''<g>
  {SHADOW.format(cx=0, rx=70, ry=10)}
  <rect x="-34" y="-50" width="26" height="46" rx="6" fill="#c62828"/><rect x="8" y="-50" width="26" height="46" rx="6" fill="#c62828"/>
  <ellipse cx="-24" cy="-4" rx="22" ry="10" fill="#222"/><ellipse cx="24" cy="-4" rx="22" ry="10" fill="#222"/>
  <ellipse cx="0" cy="-104" rx="66" ry="66" fill="#e53935"/>
  <rect x="-66" y="-84" width="132" height="18" fill="#222"/><rect x="-14" y="-88" width="28" height="26" rx="4" fill="#ffd54a"/><rect x="-7" y="-82" width="14" height="14" fill="#222"/>
  <path d="M-4 -170 v120" stroke="#fff" stroke-width="12"/>
  <path d="M-60 -130 q-30 30 -22 60" stroke="#e53935" stroke-width="26" fill="none" stroke-linecap="round"/>
  <path d="M60 -130 q30 -20 30 -54" stroke="#e53935" stroke-width="26" fill="none" stroke-linecap="round"/>
  <circle cx="-82" cy="-64" r="14" fill="#fff"/><circle cx="90" cy="-188" r="14" fill="#fff"/>
  <circle cx="0" cy="-192" r="40" fill="{pelle}"/>
  <path d="M-40 -186 Q-46 -120 0 -112 Q46 -120 40 -186 Q20 -166 0 -170 Q-20 -166 -40 -186 Z" fill="#fff"/>
  <path d="M-22 -172 q11 -10 22 0 q11 -10 22 0 q-12 10 -22 4 q-10 6 -22 -4 Z" fill="#f0f0f0"/>
  <circle cx="0" cy="-180" r="8" fill="#f2a08c"/>
  {occhio(-14, -198, 6, pelle, False, .9, (1, 1))}{occhio(14, -198, 6, pelle, False, .9, (1, 1))}
  <path d="M-22 -212 q8 -6 14 0 M8 -212 q8 -6 14 0" stroke="#fff" stroke-width="5" stroke-linecap="round"/>
  <path d="M-42 -214 Q-30 -280 30 -270 Q60 -264 66 -220 L50 -224 Q46 -250 20 -250 Z" fill="#e53935"/>
  <path d="M-46 -222 Q0 -236 46 -222 L46 -206 Q0 -218 -46 -206 Z" fill="#fff"/>
  <circle cx="64" cy="-218" r="13" fill="#fff"/>
  {stella_svg}
</g>'''


def slitta():
    """Slitta in volo con Babbo Natale e una renna davanti (piccola, per il cielo)."""
    return f'''<g>
  <path d="M-120 -10 q-10 30 20 30 h200 q30 0 34 -20" stroke="#ffd54a" stroke-width="8" fill="none" stroke-linecap="round"/>
  <path d="M-110 -20 Q-110 -90 -60 -90 L60 -90 Q80 -40 110 -30 L100 -10 L-100 -10 Z" fill="#c62828"/>
  <path d="M-100 -50 h190" stroke="#ffd54a" stroke-width="6"/>
  <rect x="-80" y="-130" width="40" height="40" rx="4" fill="#43a047"/><rect x="-64" y="-130" width="8" height="40" fill="#ffd54a"/>
  <g transform="translate(10 -40) scale(.55)">{babbo_natale()}</g>
  <path d="M110 -40 L200 -60" stroke="#7d5133" stroke-width="3"/>
  <g transform="translate(260 10) scale(.5)">{renna()}</g>
</g>'''


def stella_poly(cx, cy, r, fill="#ffd54a"):
    import math
    pts = []
    for i in range(10):
        rr = r if i % 2 == 0 else r * .45
        a = -math.pi / 2 + i * math.pi / 5
        pts.append(f"{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}" stroke="#e0a800" stroke-width="3" stroke-linejoin="round"/>'


PALLINE = [(-40, -150, "#e53935", "Rossa!", "Red!"), (36, -110, "#ffd54a", "Gialla!", "Yellow!"), (-24, -70, "#1e88e5", "Blu!", "Blue!")]


def albero(palline=False, stella=False, luci=False, spazio_stella=False):
    livelli = [(-110, 0, -90), (-90, -70, -160), (-70, -140, -230)]
    rami = "".join(f'<path d="M{l} {y} L{-l} {y} L0 {t} Z" fill="#2e7d32"/>'
                   f'<path d="M{l} {y} q{-l / 2} -14 {-l} 0 q{-l / 2} -14 {-l} 0" fill="#fff" opacity=".9"/>'
                   for l, y, t in [(-110, 0, -120), (-90, -70, -180), (-70, -140, -240)])
    out = [f'<g>{SHADOW.format(cx=0, rx=110, ry=12)}<rect x="-16" y="-10" width="32" height="20" fill="#6d4128"/>{rami}']
    if luci:
        colori = ["#ff5252", "#ffd740", "#69f0ae", "#40c4ff", "#e040fb"]
        k = 0
        for y, w in [(-20, 90), (-60, 70), (-95, 70), (-130, 55), (-165, 50), (-200, 30)]:
            for i in range(5):
                x = -w + i * (2 * w / 4)
                c = colori[(k + i) % 5]
                out.append(f'<circle cx="{x:.0f}" cy="{y}" r="7" fill="{c}"><animate attributeName="opacity" values="1;.25;1" dur="1.2s" begin="{(i + k) % 5 * .24:.2f}s" repeatCount="indefinite"/></circle>')
            k += 1
    if palline:
        for x, y, c, it, en in PALLINE:
            out.append(f'<g class="tap" data-say-it="{it}" data-say-en="{en}"><path d="M{x} {y - 16} v-10" stroke="#888" stroke-width="2"/>'
                       f'<circle cx="{x}" cy="{y}" r="16" fill="{c}"/><circle cx="{x - 5}" cy="{y - 6}" r="5" fill="#fff" opacity=".6"/></g>')
    if stella:
        out.append(f'<g class="tap" data-say-it="La stella!" data-say-en="The star!"><circle cx="0" cy="-252" r="60" fill="url(#gStella)">'
                   '<animate attributeName="r" values="50;66;50" dur="2s" repeatCount="indefinite"/></circle>'
                   + stella_poly(0, -252, 30) + '</g>')
    elif spazio_stella:
        out.append('<g><circle cx="0" cy="-262" r="26" fill="none" stroke="#fff" stroke-width="5" stroke-dasharray="8 8"/>'
                   '<text x="0" y="-250" text-anchor="middle" font-family="Arial Black,Arial" font-weight="900" font-size="34" fill="#fff">?</text>'
                   '<animate attributeName="opacity" values="1;.3;1" dur="1.4s" repeatCount="indefinite"/></g>')
    out.append('</g>')
    return "".join(out)


def regalo(colore, nastro, w=70, h=56):
    return (f'<g><rect x="{-w / 2}" y="{-h}" width="{w}" height="{h}" rx="4" fill="{colore}"/>'
            f'<rect x="{-w / 2 - 4}" y="{-h - 12}" width="{w + 8}" height="16" rx="4" fill="{colore}" stroke="#0002"/>'
            f'<rect x="-6" y="{-h - 12}" width="12" height="{h + 12}" fill="{nastro}"/>'
            f'<path d="M0 {-h - 12} q-24 -26 -26 -4 q2 10 26 4 q24 6 26 -4 q-2 -22 -26 4" fill="{nastro}"/></g>')


def pino(x, y, s=1.0, notte=False):
    c = "#2f6b4a" if not notte else "#1e4a3a"
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-8" y="-10" width="16" height="20" fill="#5d4037"/>'
            f'<path d="M-50 0 L50 0 L0 -80 Z M-40 -50 L40 -50 L0 -120 Z M-28 -95 L28 -95 L0 -150 Z" fill="{c}"/>'
            '<path d="M-50 0 q25 -10 50 0 q25 -10 50 0 M-40 -50 q20 -8 40 0 q20 -8 40 0 M-28 -95 q14 -6 28 0 q14 -6 28 0" stroke="#fff" stroke-width="6" fill="none"/>'
            '<path d="M-10 -136 L0 -150 L10 -136 Z" fill="#fff"/></g>')


def fiocchi(n=40, seed=0):
    out = ""
    for i in range(n):
        x = (i * 97 + seed * 31) % 1000
        d = 6 + (i % 5) * 1.3
        r = 3 + i % 4
        out += (f'<circle cx="{x}" cy="-10" r="{r}" fill="#fff" opacity=".9">'
                f'<animate attributeName="cy" values="-10;720" dur="{d:.1f}s" begin="{-(i * 0.73) % d:.2f}s" repeatCount="indefinite"/>'
                f'<animate attributeName="cx" values="{x};{x + 25};{x - 10};{x}" dur="{d:.1f}s" begin="{-(i * 0.73) % d:.2f}s" repeatCount="indefinite"/></circle>')
    return out


def vulcano_innevato(x, y):
    return (f'<g transform="translate({x} {y})">'
            '<path d="M-220 0 L-40 -150 L40 -150 L220 0 Z" fill="#7b6a73"/>'
            '<path d="M-40 -150 L40 -150 L90 -108 Q60 -96 40 -112 Q20 -92 0 -110 Q-20 -92 -44 -112 Q-66 -96 -90 -108 Z" fill="#fff"/>'
            '<path d="M-40 -150 L40 -150 L30 -140 L-30 -140 Z" fill="#4e3d45"/></g>')


def scena_neve(tipo="giorno", primo_piano="", extra_dietro="", neve=True, casa=False, n_fiocchi=40):
    if tipo == "notte":
        cielo = ('<rect width="1000" height="700" fill="url(#gCieloNotteNeve)"/>'
                 + stelle([(60, 50), (150, 130), (260, 40), (340, 110), (450, 60), (520, 150), (600, 40), (880, 260),
                           (930, 60), (230, 220), (410, 230), (700, 170), (90, 280), (980, 180)])
                 + luna(860, 110))
        monti = '<path d="M0 420 L120 300 L240 400 L380 280 L520 420 Z" fill="#3c4f8a"/><path d="M90 330 L120 300 L150 330 Z M350 310 L380 280 L410 310 Z" fill="#dfe8ff"/>'
        neve1, neve2 = "#c7d4ee", "#aebfe3"
        notte = True
    else:
        cielo = ('<rect width="1000" height="700" fill="url(#gCieloNeve)"/>'
                 + (nuvola(250, 110, 1.1, 24) + nuvola(560, 70, .9, 30) + nuvola(880, 130, .8, 26)).replace('fill="#fff"', 'fill="#f4f8fc"'))
        monti = '<path d="M0 420 L120 300 L240 400 L380 280 L520 420 Z" fill="#b6c8e8"/><path d="M90 330 L120 300 L150 330 Z M350 310 L380 280 L410 310 Z" fill="#fff"/>'
        neve1, neve2 = "url(#gNeve1)", "url(#gNeve2)"
        notte = False
    vul = vulcano_innevato(760, 410)
    colline = f'<path d="M0 470 Q180 390 380 440 T760 420 T1000 430 L1000 700 L0 700 Z" fill="{neve2}"/>'
    pini = pino(70, 470, .9, notte) + pino(150, 455, .7, notte) + pino(930, 440, .8, notte) + pino(990, 470, 1.0, notte)
    casetta = ""
    if casa:
        casetta = ('<g transform="translate(560 470)"><rect x="-60" y="-70" width="120" height="70" fill="#b5653a"/>'
                   '<path d="M-76 -66 L0 -130 L76 -66 Z" fill="#8e3b2a"/><path d="M-80 -62 L0 -134 L80 -62 L72 -54 L0 -118 L-72 -54 Z" fill="#fff"/>'
                   '<rect x="-14" y="-44" width="28" height="44" fill="#6d4128"/>'
                   '<rect x="-48" y="-52" width="26" height="24" fill="#ffd27a"/><rect x="22" y="-52" width="26" height="24" fill="#ffd27a"/>'
                   '<circle cx="-35" cy="-40" r="40" fill="url(#gCalda)"/><circle cx="35" cy="-40" r="40" fill="url(#gCalda)"/></g>')
    prato = f'<path d="M0 560 Q250 520 500 555 T1000 545 L1000 700 L0 700 Z" fill="{neve1}"/>'
    impronte = "".join(f'<ellipse cx="{x}" cy="{y}" rx="9" ry="5" fill="#c9dcf0" opacity=".8"/>'
                       for x, y in [(80, 690), (120, 670), (160, 685), (200, 662), (240, 676)]) if not notte else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">{DEFS_NEVE}{cielo}{monti}{vul}{extra_dietro}'
            f'{colline}{pini}{casetta}{prato}{impronte}{primo_piano}{fiocchi(n_fiocchi) if neve else ""}</svg>')
