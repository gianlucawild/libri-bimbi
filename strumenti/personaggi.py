"""Personaggi del libro. Ogni funzione restituisce un <g> con i piedi a y=0, centrato su x=0, rivolto a destra."""

SHADOW = '<ellipse cx="{cx}" cy="4" rx="{rx}" ry="{ry}" fill="#1b3a1b" opacity=".18"/>'


def blink(cx, cy, rx, ry, color, delay=0.0):
    """Palpebra che si chiude ogni tanto."""
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx + 1}" ry="0" fill="{color}">'
            f'<animate attributeName="ry" values="0;0;{ry + 1};0" keyTimes="0;.92;.96;1" dur="4.5s" begin="{delay}s" repeatCount="indefinite"/>'
            f'</ellipse>')


def occhio(cx, cy, r, pelle, chiuso=False, delay=0.0, sguardo=(3, 1)):
    if chiuso:
        return (f'<path d="M{cx - r} {cy} q{r} {r * .9} {2 * r} 0" stroke="#2a2a2a" stroke-width="{max(3, r * .35):.1f}" '
                f'fill="none" stroke-linecap="round"/>')
    dx, dy = sguardo
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r * 1.15:.1f}" fill="#fff"/>'
            f'<circle cx="{cx + dx}" cy="{cy + dy}" r="{r * .62:.1f}" fill="#2a2a2a"/>'
            f'<circle cx="{cx + dx + r * .25:.1f}" cy="{cy + dy - r * .3:.1f}" r="{r * .22:.1f}" fill="#fff"/>'
            + blink(cx, cy, r, r * 1.15, pelle, delay))


def bocca(x, y, w, tipo):
    if tipo == "sorriso":
        return f'<path d="M{x} {y} q{w / 2} {w * .45} {w} 0" stroke="#3b2418" stroke-width="4" fill="none" stroke-linecap="round"/>'
    if tipo == "aperta":
        return (f'<path d="M{x} {y} q{w / 2} {w * .9} {w} 0 z" fill="#8e2b3a"/>'
                f'<path d="M{x + w * .25} {y + w * .38} q{w * .25} {-w * .18} {w * .5} 0" fill="#ff8fa0"/>')
    if tipo == "o":
        return f'<ellipse cx="{x + w / 2}" cy="{y + 4}" rx="{w * .22}" ry="{w * .28}" fill="#8e2b3a"/>'
    return ""


# ---------------------------------------------------------------- DINO
def dino(occhi="aperti", boccat="sorriso", corpo="#6cc24a", scuro="#4e9a33", pancia="#c9eea8", delay=0.0):
    sp = "".join(
        f'<path d="M{x - 16} {y + 8} Q{x} {y - 40} {x + 16} {y + 8} Z" fill="url(#gSpine)"/>'
        for x, y in [(-80, -113), (-50, -127), (-18, -132), (14, -129), (42, -118)])
    return f'''<g>
  {SHADOW.format(cx=-20, rx=120, ry=14)}
  <path d="M-70 -70 C-140 -70 -190 -40 -225 -75 C-205 -20 -130 -8 -60 -28 Z" fill="{corpo}"/>
  <path d="M-75 -40 q-8 40 4 42 h34 q8 0 6 -10 l-6 -34 Z" fill="{scuro}"/>
  {sp}
  <ellipse cx="-15" cy="-72" rx="88" ry="64" fill="{corpo}"/>
  <ellipse cx="0" cy="-58" rx="58" ry="42" fill="{pancia}"/>
  <path d="M-38 -60 q30 10 62 0 M-34 -44 q28 10 56 0" stroke="#aedb86" stroke-width="4" fill="none" stroke-linecap="round"/>
  <path d="M30 -110 Q45 -150 70 -158 L100 -130 Q80 -100 60 -80 Z" fill="{corpo}"/>
  <ellipse cx="74" cy="-160" rx="50" ry="42" fill="{corpo}"/>
  <ellipse cx="110" cy="-146" rx="32" ry="26" fill="{corpo}"/>
  <circle cx="126" cy="-156" r="3" fill="{scuro}"/>
  {occhio(78, -170, 14, corpo, occhi == "chiusi", delay)}
  <circle cx="98" cy="-136" r="10" fill="#ff8fa0" opacity=".55"/>
  {bocca(98, -132, 30, boccat)}
  <path d="M52 -82 q22 4 26 22" stroke="{corpo}" stroke-width="15" fill="none" stroke-linecap="round"/>
  <path d="M0 -24 q-6 24 4 26 h34 q8 0 6 -10 l-8 -22 Z" fill="{scuro}"/>
  <path d="M10 2 h8 M24 2 h8" stroke="#2f6b1f" stroke-width="3" stroke-linecap="round"/>
</g>'''


# ---------------------------------------------------------------- ADAM (bambino generico)
def adam(posa="saluta", pigiama=False, occhi="aperti", boccat="sorriso"):
    maglia = "#4f86f7" if not pigiama else "#a98be0"
    maglia2 = "#3b6fd8" if not pigiama else "#8f6fd0"
    pant = "#2f4058" if not pigiama else "#a98be0"
    pelle = "#f3c9a5"
    braccia = {
        "saluta": ('M-30 -128 q-22 26 -26 52', 'M30 -128 q26 -20 34 -58'),
        "giu": ('M-30 -128 q-18 28 -20 56', 'M30 -128 q18 28 20 56'),
        "su": ('M-30 -128 q-30 -18 -40 -56', 'M30 -128 q30 -18 40 -56'),
        "corre": ('M-30 -128 q-30 10 -40 34', 'M30 -128 q30 -14 44 -38'),
        "indica": ('M-30 -128 q-18 28 -20 56', 'M30 -128 q34 -2 64 -10'),
    }[posa]
    mani = {
        "saluta": [(-56, -76), (64, -186)], "giu": [(-50, -72), (50, -72)], "su": [(-70, -184), (70, -184)],
        "corre": [(-70, -94), (74, -166)], "indica": [(-50, -72), (94, -138)],
    }[posa]
    gambe = ('<path d="M-14 -60 l-10 58" stroke="{p}" stroke-width="22" stroke-linecap="round"/>'
             '<path d="M14 -60 l12 58" stroke="{p}" stroke-width="22" stroke-linecap="round"/>')
    if posa == "corre":
        gambe = ('<path d="M-14 -60 l-30 46" stroke="{p}" stroke-width="22" stroke-linecap="round"/>'
                 '<path d="M14 -60 l24 54" stroke="{p}" stroke-width="22" stroke-linecap="round"/>')
    scarpe = ([(-26, -2), (28, -2)] if posa != "corre" else [(-48, -12), (40, -4)])
    occhi_svg = (occhio(-15, -200, 7, pelle, occhi == "chiusi", .7, (1, 1))
                 + occhio(15, -200, 7, pelle, occhi == "chiusi", .7, (1, 1)))
    righe = "" if not pigiama else "".join(
        f'<circle cx="{x}" cy="{y}" r="4" fill="#fff" opacity=".7"/>' for x, y in [(-12, -120), (14, -105), (-6, -88), (16, -76)])
    logo = "" if pigiama else '<path d="M-10 -100 q6 -16 20 -8 q8 -2 8 6 l-4 2 q-4 10 -16 8 z" fill="#8fdc6a"/>'
    return f'''<g>
  {SHADOW.format(cx=0, rx=48, ry=8)}
  {gambe.format(p=pant)}
  {''.join(f'<ellipse cx="{x}" cy="{y}" rx="17" ry="9" fill="#e74c3c"/><path d="M{x - 12} {y + 4} h24" stroke="#fff" stroke-width="3"/>' for x, y in scarpe)}
  <path d="{braccia[0]}" stroke="{maglia2}" stroke-width="18" fill="none" stroke-linecap="round"/>
  <path d="{braccia[1]}" stroke="{maglia2}" stroke-width="18" fill="none" stroke-linecap="round"/>
  {''.join(f'<circle cx="{x}" cy="{y}" r="10" fill="{pelle}"/>' for x, y in mani)}
  <path d="M-34 -136 q34 -12 68 0 l4 76 q-38 10 -76 0 Z" fill="{maglia}"/>
  {righe}{logo}
  <rect x="-9" y="-160" width="18" height="18" fill="{pelle}"/>
  <circle cx="-44" cy="-196" r="9" fill="{pelle}"/><circle cx="44" cy="-196" r="9" fill="{pelle}"/>
  <circle cx="0" cy="-198" r="44" fill="{pelle}"/>
  <path d="M-46 -200 Q-50 -250 0 -246 Q48 -252 46 -200 Q40 -224 20 -228 Q24 -216 8 -218 Q0 -232 -14 -226 Q-30 -228 -46 -200 Z" fill="#6b4226"/>
  {occhi_svg}
  <circle cx="-26" cy="-182" r="8" fill="#ff9e9e" opacity=".55"/><circle cx="26" cy="-182" r="8" fill="#ff9e9e" opacity=".55"/>
  {bocca(-12, -180, 24, boccat)}
</g>'''


# ---------------------------------------------------------------- TRICKY triceratopo
def tricky(boccat="sorriso"):
    corpo, scuro = "#ffb04a", "#e08a1e"
    return f'''<g>
  {SHADOW.format(cx=-10, rx=130, ry=14)}
  <path d="M-90 -60 C-150 -60 -180 -40 -200 -60 C-180 -20 -130 -12 -80 -24 Z" fill="{corpo}"/>
  <rect x="-90" y="-50" width="30" height="52" rx="12" fill="{scuro}"/>
  <ellipse cx="-30" cy="-72" rx="100" ry="62" fill="{corpo}"/>
  <ellipse cx="-20" cy="-50" rx="70" ry="30" fill="#ffd28a"/>
  <rect x="-10" y="-50" width="30" height="52" rx="12" fill="{scuro}"/>
  <path d="M40 -170 Q100 -210 130 -150 Q140 -110 100 -90 L50 -100 Z" fill="#9b59b6"/>
  {''.join(f'<circle cx="{x}" cy="{y}" r="7" fill="#c39bd3"/>' for x, y in [(70, -175), (100, -170), (118, -140)])}
  <ellipse cx="100" cy="-110" rx="52" ry="40" fill="{corpo}"/>
  <path d="M140 -110 q30 6 22 26 q-16 -2 -26 -8 Z" fill="#d35400"/>
  <path d="M82 -142 l-6 -44 l18 40 Z M112 -142 l14 -42 l2 44 Z" fill="#fff4d6"/>
  <path d="M146 -118 l14 -20 l-2 22 Z" fill="#fff4d6"/>
  {occhio(108, -122, 11, corpo, False, 1.3)}
  {bocca(118, -96, 22, boccat)}
</g>'''


# ---------------------------------------------------------------- PTERA pterodattilo (in volo)
def ptera(boccat="sorriso"):
    corpo, ali = "#a66bd6", "#8a4fc0"
    ala = lambda s, d: (f'<path d="M0 0 L{s * 150} -40 L{s * 120} 10 L{s * 90} 0 L{s * 60} 18 Z" fill="{ali}">'
                        f'<animateTransform attributeName="transform" type="rotate" values="{s * -18} 0 0;{s * 14} 0 0;{s * -18} 0 0" dur="1.1s" begin="{d}s" repeatCount="indefinite"/></path>')
    return f'''<g>
  <g transform="translate(0 -20)">{ala(-1, 0)}</g>
  <ellipse cx="0" cy="-10" rx="46" ry="26" fill="{corpo}"/>
  <ellipse cx="4" cy="0" rx="28" ry="14" fill="#d7b6f0"/>
  <g transform="translate(0 -20)">{ala(1, 0)}</g>
  <circle cx="48" cy="-36" r="24" fill="{corpo}"/>
  <path d="M40 -56 L-6 -76 L46 -46 Z" fill="#7a3fb0"/>
  <path d="M66 -38 L118 -28 L66 -24 Z" fill="#f5b041"/>
  {occhio(54, -42, 8, corpo, False, 2.1)}
  <path d="M-10 12 l-6 14 M10 12 l6 14" stroke="#7a3fb0" stroke-width="5" stroke-linecap="round"/>
</g>'''


# ---------------------------------------------------------------- STEGGY stegosauro
def steggy(boccat="sorriso"):
    corpo, scuro = "#5dade2", "#3b8cc4"
    placche = "".join(
        f'<path d="M{x - 18} {y + 10} L{x} {y - 34} L{x + 18} {y + 10} Z" fill="{c}" stroke="#c0392b" stroke-width="2"/>'
        for (x, y), c in zip([(-110, -100), (-74, -126), (-36, -136), (2, -130), (36, -112)],
                             ["#ff7f50", "#ff6347", "#ff7f50", "#ff6347", "#ff7f50"]))
    return f'''<g>
  {SHADOW.format(cx=-20, rx=140, ry=14)}
  <path d="M-120 -60 C-180 -60 -210 -50 -240 -70 C-220 -20 -160 -14 -110 -26 Z" fill="{corpo}"/>
  <path d="M-226 -66 l-14 -24 l22 14 Z M-206 -60 l-6 -26 l16 18 Z" fill="#fff4d6"/>
  {placche}
  <rect x="-100" y="-50" width="30" height="52" rx="12" fill="{scuro}"/>
  <ellipse cx="-40" cy="-74" rx="100" ry="58" fill="{corpo}"/>
  <ellipse cx="-30" cy="-50" rx="70" ry="24" fill="#aed6f1"/>
  <rect x="-10" y="-46" width="30" height="48" rx="12" fill="{scuro}"/>
  <path d="M50 -90 Q80 -110 100 -90 L80 -60 Z" fill="{corpo}"/>
  <ellipse cx="104" cy="-82" rx="32" ry="24" fill="{corpo}"/>
  {occhio(110, -86, 8, corpo, False, 2.7)}
  {bocca(112, -72, 18, boccat)}
</g>'''


# ---------------------------------------------------------------- MAMMA BRACHIOSAURO
def brachio(testa_giu=False, occhi="aperti", boccat="sorriso", s_collo=1.0):
    corpo, scuro, pancia = "#3fbfa6", "#2a9c86", "#a8eadc"
    if testa_giu:
        collo = 'M40 -200 C110 -300 260 -300 250 -170'
        testa = (250, -150)
    else:
        collo = 'M40 -200 C70 -330 110 -420 140 -470'
        testa = (160, -480)
    tx, ty = testa
    return f'''<g>
  {SHADOW.format(cx=0, rx=200, ry=20)}
  <path d="M-140 -150 C-250 -150 -320 -110 -360 -150 C-320 -60 -230 -60 -130 -90 Z" fill="{corpo}"/>
  <rect x="-130" y="-120" width="52" height="122" rx="20" fill="{scuro}"/>
  <rect x="40" y="-120" width="52" height="122" rx="20" fill="{scuro}"/>
  <ellipse cx="-20" cy="-170" rx="160" ry="100" fill="{corpo}"/>
  <ellipse cx="-10" cy="-130" rx="110" ry="50" fill="{pancia}"/>
  {''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#2a9c86" opacity=".5"/>' for x, y, r in [(-90, -220, 14), (-40, -240, 10), (10, -225, 12), (-120, -180, 9)])}
  <path d="{collo}" stroke="{corpo}" stroke-width="64" fill="none" stroke-linecap="round"/>
  <rect x="-90" y="-110" width="52" height="112" rx="20" fill="{corpo}"/>
  <rect x="80" y="-110" width="52" height="112" rx="20" fill="{corpo}"/>
  <g transform="translate({tx} {ty})">
    <ellipse cx="0" cy="0" rx="58" ry="42" fill="{corpo}"/>
    <ellipse cx="30" cy="10" rx="40" ry="28" fill="{corpo}"/>
    <path d="M-20 -36 q10 -20 30 -12" stroke="{scuro}" stroke-width="10" fill="none" stroke-linecap="round"/>
    {occhio(8, -10, 13, corpo, occhi == "chiusi", 1.8)}
    <circle cx="36" cy="16" r="10" fill="#ff8fa0" opacity=".5"/>
    {bocca(34, 18, 30, boccat)}
    <path d="M-30 -30 l-8 -16 M-18 -38 l-2 -18" stroke="#2c3e50" stroke-width="4" stroke-linecap="round"/>
  </g>
</g>'''


# ---------------------------------------------------------------- UOVO e PALLINO
def uovo(dondola=True, crepe=0):
    anim = ('<animateTransform attributeName="transform" type="rotate" values="-6 0 0;6 0 0;-6 0 0" dur="1.6s" repeatCount="indefinite"/>'
            if dondola else "")
    crepa = ""
    if crepe >= 1:
        crepa += '<path d="M-40 -90 l14 10 l-6 14 l16 8 l-4 14" stroke="#5b4636" stroke-width="4" fill="none" stroke-linejoin="round"/>'
    if crepe >= 2:
        crepa += '<path d="M44 -110 l-12 12 l10 10 l-14 12" stroke="#5b4636" stroke-width="4" fill="none" stroke-linejoin="round"/>'
    return f'''<g>
  {SHADOW.format(cx=0, rx=58, ry=10)}
  <g>{anim}
  <path d="M0 -150 C50 -150 66 -60 62 -40 C58 -10 30 2 0 2 C-30 2 -58 -10 -62 -40 C-66 -60 -50 -150 0 -150 Z" fill="url(#gUovo)"/>
  {''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .85:.1f}" fill="#3d7bd9"/>' for x, y, r in [(-24, -110, 11), (18, -96, 14), (-34, -60, 12), (22, -50, 10), (0, -20, 9), (36, -126, 7), (-6, -132, 6)])}
  <ellipse cx="-22" cy="-118" rx="10" ry="18" fill="#fff" opacity=".45" transform="rotate(20 -22 -118)"/>
  {crepa}
  </g>
</g>'''


def pallino(occhi="aperti", boccat="sorriso", con_guscio=True):
    corpo = "#5fd3bf"
    guscio = ('<path d="M-62 -10 l12 -24 l14 16 l14 -22 l14 20 l14 -24 l14 20 l14 -18 l10 26 C60 10 30 14 0 14 C-30 14 -60 10 -62 -10 Z" fill="url(#gUovo)"/>'
              if con_guscio else "")
    return f'''<g>
  {SHADOW.format(cx=0, rx=60, ry=10)}
  <path d="M-30 -30 C-70 -30 -90 -20 -100 -36 C-90 -6 -60 -4 -30 -12 Z" fill="{corpo}"/>
  <ellipse cx="0" cy="-36" rx="44" ry="34" fill="{corpo}"/>
  <path d="M20 -50 C30 -90 40 -110 56 -120" stroke="{corpo}" stroke-width="26" fill="none" stroke-linecap="round"/>
  <ellipse cx="62" cy="-126" rx="28" ry="22" fill="{corpo}"/>
  {''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#3d7bd9"/>' for x, y, r in [(-16, -44, 7), (10, -54, 5), (-2, -24, 5), (24, -30, 4), (60, -142, 4)])}
  {occhio(66, -132, 9, corpo, occhi == "chiusi", .4)}
  <circle cx="80" cy="-118" r="6" fill="#ff8fa0" opacity=".55"/>
  {bocca(70, -116, 16, boccat)}
  {guscio}
</g>'''


def piazza(x, y, s, contenuto, flip=False, tap=None):
    """Mette un personaggio nella scena. tap=(frase_it, frase_en) lo rende toccabile."""
    sx = -s if flip else s
    g = f'<g transform="translate({x} {y}) scale({sx} {s})">{contenuto}</g>'
    if tap:
        it, en = tap
        g = f'<g class="tap" data-say-it="{it}" data-say-en="{en}">{g}</g>'
    return g
