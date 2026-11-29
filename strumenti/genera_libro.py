"""Genera le illustrazioni di 'Adam, Dino e l'uovo misterioso'.
Uso: python3 genera_libro.py <cartella_img> <cartella_icone>
"""
import os, sys
from personaggi import dino, adam, tricky, ptera, steggy, brachio, uovo, pallino, piazza
from scene import scena, DEFS

OUT, ICONS = sys.argv[1], sys.argv[2]

T_DINO = ("Ciao, sono Dino!", "Hi, I'm Dino!")
T_ROAR = ("ROAR!", "ROAR!")
T_ADAM = ("Ciao, sono Adam!", "Hi, I'm Adam!")
T_UOVO = ("Di chi sarà quest'uovo?", "Whose egg could this be?")
T_TRICKY = ("Le mie uova sono gialle!", "My eggs are yellow!")
T_PTERA = ("Le mie uova sono piccole piccole!", "My eggs are tiny!")
T_STEGGY = ("Le mie uova sono a righe!", "My eggs are striped!")
T_MAMMA = ("Grazie, bambini!", "Thank you, children!")
T_PALLINO = ("Ciao! Io sono Pallino!", "Hello! I'm Dotty!")
NUMERI = [("uno!", "one!"), ("due!", "two!"), ("tre!", "three!")]


def nido(x, y, tipo, s=1.0):
    """Nido con tre uova da contare toccandole."""
    out = [f'<g transform="translate({x} {y}) scale({s})">',
           '<ellipse cx="0" cy="0" rx="95" ry="26" fill="#8d6e3f"/><ellipse cx="0" cy="-6" rx="82" ry="16" fill="#b08a52"/>']
    for (dx, (it, en)) in zip([-46, 0, 46], NUMERI):
        if tipo == "gialle":
            uovo_svg = f'<ellipse cx="{dx}" cy="-34" rx="22" ry="29" fill="#ffd54a" stroke="#e0b020" stroke-width="3"/>'
        elif tipo == "piccole":
            uovo_svg = f'<ellipse cx="{dx * .6:.0f}" cy="-18" rx="9" ry="12" fill="#f5eedc" stroke="#d8ccae" stroke-width="2"/>'
        else:  # a righe
            uovo_svg = (f'<ellipse cx="{dx}" cy="-34" rx="22" ry="29" fill="#fff4e6" stroke="#d9c7a8" stroke-width="3"/>'
                        f'<path d="M{dx - 20} -44 h40 M{dx - 22} -32 h44 M{dx - 19} -20 h38" stroke="#e67e22" stroke-width="5"/>')
        out.append(f'<g class="tap" data-say-it="{it}" data-say-en="{en}">{uovo_svg}</g>')
    out.append('</g>')
    return "".join(out)


def punto_domanda(x, y):
    return (f'<g><g transform="translate({x} {y})">'
            '<circle r="44" fill="#fff" stroke="#5b8def" stroke-width="5"/>'
            '<text y="22" text-anchor="middle" font-family="Arial Black,Arial" font-weight="900" font-size="64" fill="#5b8def">?</text></g>'
            '<animateTransform attributeName="transform" type="translate" values="0 0;0 -12;0 0" dur="1.6s" repeatCount="indefinite"/></g>')


def cuori(punti):
    out = ""
    for i, (x, y) in enumerate(punti):
        out += (f'<path d="M{x} {y} c-10 -14 -30 -4 -20 12 l20 18 l20 -18 c10 -16 -10 -26 -20 -12 z" fill="#ff6f91">'
                f'<animateTransform attributeName="transform" type="translate" values="0 0;0 -30;0 0" dur="{2 + i * .4}s" repeatCount="indefinite"/>'
                f'<animate attributeName="opacity" values="1;.4;1" dur="{2 + i * .4}s" repeatCount="indefinite"/></path>')
    return out


def scintille(punti, col="#ffe066"):
    out = ""
    for i, (x, y) in enumerate(punti):
        out += (f'<path d="M{x} {y - 16} L{x + 4} {y - 4} L{x + 16} {y} L{x + 4} {y + 4} L{x} {y + 16} L{x - 4} {y + 4} L{x - 16} {y} L{x - 4} {y - 4} Z" fill="{col}">'
                f'<animate attributeName="opacity" values="0;1;0" dur="1.4s" begin="{i * .25}s" repeatCount="indefinite"/></path>')
    return out


def coriandoli():
    out = ""
    colori = ["#ff6f91", "#ffd54a", "#5b8def", "#6cc24a", "#a66bd6", "#ff8a65"]
    for i in range(36):
        x = 30 + (i * 137) % 940
        d = 3 + (i % 5) * .7
        c = colori[i % len(colori)]
        out += (f'<rect x="{x}" y="-20" width="12" height="18" rx="3" fill="{c}" transform="rotate({i * 23} {x} 0)">'
                f'<animate attributeName="y" values="-30;720" dur="{d}s" begin="{(i % 7) * .5}s" repeatCount="indefinite"/></rect>')
    return out


def linee_movimento(x, y):
    return "".join(f'<path d="M{x - 40 - i * 10} {y + i * 30} h-{60 - i * 10}" stroke="#fff" stroke-width="8" stroke-linecap="round" opacity=".8"/>'
                   for i in range(3))


def onde_urto(x, y):
    return "".join(f'<path d="M{x} {y - 60 + i * 50} l40 -10 l-20 20 l40 -6" stroke="#5d4037" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round">'
                   f'<animate attributeName="opacity" values="1;0;1" dur=".6s" begin="{i * .2}s" repeatCount="indefinite"/></path>' for i in range(3))


def trema(contenuto):
    return (f'<g>{contenuto}<animateTransform attributeName="transform" type="translate" '
            'values="0 0;-6 3;6 -3;-4 2;4 -2;0 0;0 0" dur=".9s" repeatCount="indefinite"/></g>')


def rotola_dentro(contenuto):
    """L'uovo entra rotolando dalla collina e si ferma."""
    return (f'<g><g>{contenuto}<animateTransform attributeName="transform" type="rotate" values="-360 0 -70;0 0 -70" dur="2.4s" fill="freeze" additive="sum"/></g>'
            '<animateTransform attributeName="transform" type="translate" values="-420 -140;0 0" dur="2.4s" fill="freeze"/></g>')


pagine = {}

# 1 — Copertina
pagine["p01"] = scena("giorno",
    piazza(270, 640, 1.05, dino(), tap=T_DINO) + piazza(540, 650, 1, adam("saluta"), tap=T_ADAM)
    + piazza(750, 650, .95, uovo(), tap=T_UOVO) + piazza(860, 260, .8, ptera(), tap=T_PTERA))

# 2 — La valle e Dino
pagine["p02"] = scena("giorno", piazza(470, 650, 1.35, dino(), tap=T_DINO))

# 3 — Adam corre da Dino
pagine["p03"] = scena("giorno",
    piazza(260, 655, 1.05, adam("corre"), tap=("Ciao Dino! Che cosa facciamo oggi?", "Hi Dino! What shall we do today?"))
    + piazza(730, 645, 1.15, dino(), flip=True, tap=T_DINO))

# 4 — L'uovo rotola giù dalla collina
pagine["p04"] = scena("giorno",
    piazza(190, 660, .95, adam("giu", boccat="o"), tap=("Oh! Un uovo!", "Oh! An egg!"))
    + piazza(820, 650, 1.05, dino(boccat="o"), flip=True, tap=("Oh! Un uovo!", "Oh! An egg!"))
    + linee_movimento(450, 520)
    + f'<g transform="translate(510 650)"><g class="tap" data-say-it="Rotola, rotola!" data-say-en="Roll, roll!">{rotola_dentro(uovo(dondola=False))}</g></g>')

# 5 — Di chi sarà?
pagine["p05"] = scena("giorno",
    piazza(270, 660, 1, adam("indica"), tap=T_ADAM) + piazza(520, 660, 1, uovo(), tap=T_UOVO)
    + piazza(790, 650, 1.05, dino(), flip=True, tap=T_DINO) + punto_domanda(520, 400))

# 6 — Tricky il triceratopo
pagine["p06"] = scena("giorno",
    nido(140, 665, "gialle", .9) + piazza(370, 650, .95, tricky(), tap=T_TRICKY)
    + piazza(610, 660, .7, uovo(), tap=T_UOVO) + piazza(740, 665, .85, adam("indica"), flip=True, tap=("È tuo quest'uovo?", "Is this your egg?"))
    + piazza(900, 660, .8, dino(), flip=True, tap=T_DINO), palme=False)

# 7 — Ptera lo pterodattilo
rupe = ('<path d="M780 470 L800 300 Q860 260 920 290 L960 470 Z" fill="#9c8a7a"/><path d="M800 300 Q860 260 920 290 L912 306 Q860 284 806 316 Z" fill="#6cc24a"/>'
        + nido(860, 300, "piccole", .7))
pagine["p07"] = scena("giorno",
    f'<g><g transform="translate(500 250) scale(1.25)"><g class="tap" data-say-it="{T_PTERA[0]}" data-say-en="{T_PTERA[1]}">{ptera()}</g></g>'
    '<animateTransform attributeName="transform" type="translate" values="0 0;-30 -20;0 0" dur="4s" repeatCount="indefinite"/></g>'
    + piazza(180, 660, .9, adam("su"), tap=("È tuo quest'uovo?", "Is this your egg?"))
    + piazza(350, 665, .7, uovo(), tap=T_UOVO) + piazza(560, 655, .9, dino(), tap=T_DINO),
    extra_dietro=rupe, vulc=(560, 420), palme=False)

# 8 — Steggy lo stegosauro, vicino al fiume
pagine["p08"] = scena("giorno",
    nido(120, 670, "righe", .85) + piazza(420, 650, .9, steggy(), tap=T_STEGGY)
    + piazza(640, 668, .65, uovo(), tap=T_UOVO) + piazza(770, 670, .8, adam("indica"), flip=True, tap=("È tuo quest'uovo?", "Is this your egg?"))
    + piazza(920, 668, .75, dino(), flip=True, tap=T_DINO), fiume=True, palme=False)

# 9 — La terra trema
pagine["p09"] = scena("giorno",
    trema(piazza(210, 665, .9, adam("su", boccat="o"), tap=("Che cos'è?", "What's that?"))
          + piazza(450, 660, .9, dino(boccat="o"), tap=("BUM! BUM! BUM!", "BOOM! BOOM! BOOM!"))
          + piazza(620, 668, .7, uovo(), tap=T_UOVO))
    + piazza(1090, 700, .95, brachio(), flip=True, tap=("BUM! BUM! BUM!", "BOOM! BOOM! BOOM!"))
    + onde_urto(720, 600), palme=False)

# 10 — Mamma Brachiosauro
pagine["p10"] = scena("giorno",
    piazza(140, 665, .8, adam("saluta"), tap=T_ADAM) + piazza(310, 660, .75, dino(), tap=T_DINO)
    + piazza(460, 668, .8, uovo(), tap=T_UOVO)
    + piazza(760, 690, .8, brachio(testa_giu=True), flip=True, tap=T_MAMMA)
    + cuori([(560, 420), (610, 380), (500, 380)]), vulc=(380, 420), palme=False)

# 11 — Crac!
pagine["p11"] = scena("giorno",
    piazza(150, 670, .75, adam("su", boccat="o"), tap=("Crac! Crac!", "Crack! Crack!"))
    + piazza(870, 665, .75, dino(boccat="o"), flip=True, tap=("Crac! Crac!", "Crack! Crack!"))
    + f'<g transform="translate(500 670) scale(1.7)"><g class="tap" data-say-it="Crac!" data-say-en="Crack!">{uovo(crepe=2).replace("dur=\"1.6s\"", "dur=\".5s\"")}</g></g>'
    + scintille([(380, 330), (630, 300), (330, 470), (680, 450), (500, 250)]))

# 12 — Pallino
pagine["p12"] = scena("giorno",
    piazza(140, 665, .75, adam("su"), tap=T_ADAM) + piazza(320, 660, .72, dino(), tap=T_DINO)
    + piazza(470, 672, 1.25, pallino(), tap=T_PALLINO)
    + piazza(900, 690, .7, brachio(testa_giu=True), flip=True, tap=T_MAMMA)
    + scintille([(450, 400), (620, 380), (540, 330)]), palme=False)

# 13 — Festa!
pagine["p13"] = scena("giorno",
    piazza(780, 250, .7, ptera(), tap=T_PTERA)
    + piazza(110, 640, .55, tricky(), tap=T_TRICKY) + piazza(950, 640, .5, steggy(), flip=True, tap=T_STEGGY)
    + piazza(290, 668, .8, adam("su"), tap=("Evviva!", "Hooray!"))
    + piazza(470, 662, .8, dino(boccat="aperta"), tap=T_ROAR)
    + piazza(650, 672, .75, pallino(boccat="aperta", con_guscio=False), tap=T_ROAR)
    + coriandoli(), palme=False)

# 14 — Tramonto
pagine["p14"] = scena("tramonto",
    piazza(170, 665, .8, adam("giu"), tap=T_ADAM) + piazza(340, 660, .75, dino(), tap=T_DINO)
    + piazza(880, 690, .75, brachio(testa_giu=True), flip=True, tap=T_MAMMA)
    + piazza(530, 672, .85, pallino(occhi="chiusi", con_guscio=False), tap=("Che sonno...", "So sleepy...")),
    vulc=(500, 420), palme=True)

# 15 — Buonanotte
pagine["p15"] = scena("notte",
    piazza(160, 668, .8, adam("saluta", pigiama=True), tap=("Buonanotte!", "Good night!"))
    + piazza(340, 662, .72, dino(occhi="chiusi"), tap=("Buonanotte, Adam!", "Good night, Adam!"))
    + piazza(880, 690, .75, brachio(testa_giu=True, occhi="chiusi"), flip=True, tap=("Buonanotte, piccolo mio.", "Good night, my little one."))
    + piazza(530, 672, .85, pallino(occhi="chiusi", con_guscio=False), tap=("Buonanotte!", "Good night!")),
    vulc=(500, 420))

# 16 — Fine
pagine["p16"] = scena("notte",
    '<text x="500" y="380" text-anchor="middle" font-family="Arial Black,Arial" font-size="150" font-weight="900" fill="#fdf3b5" stroke="#16275a" stroke-width="6" paint-order="stroke">FINE</text>'
    + piazza(380, 668, .6, dino(occhi="chiusi"), tap=("Buonanotte!", "Good night!"))
    + piazza(620, 672, .65, pallino(occhi="chiusi", con_guscio=False), tap=("Buonanotte!", "Good night!")),
    vulc=(760, 420))

os.makedirs(OUT, exist_ok=True)
for f in os.listdir(OUT):
    if f.endswith(".svg"):
        os.remove(os.path.join(OUT, f))
for nome, svg in pagine.items():
    open(os.path.join(OUT, nome + ".svg"), "w").write(svg)
open(os.path.join(OUT, "copertina.svg"), "w").write(pagine["p01"])

# Icona dell'app: Dino su fondo giallo
icona = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">{DEFS}'
         '<rect width="512" height="512" rx="110" fill="#ffd54a"/>'
         f'<g transform="translate(305 440) scale(1.2)">{dino()}</g></svg>')
os.makedirs(ICONS, exist_ok=True)
open(os.path.join(ICONS, "icona.svg"), "w").write(icona)
print("ok", len(pagine), "pagine")
