"""Genera le illustrazioni di 'Adam, Dino e la stella di Natale'.
Uso: python3 genera_natale.py <cartella_img>
"""
import os, sys
from personaggi import dino, piazza
from natale import (adam_inverno, dino_inverno, coniglio, carota, orso, renna, babbo_natale, slitta,
                    albero, regalo, stella_poly, scena_neve)

OUT = sys.argv[1]

T_ADAM = ("Ciao, sono Adam!", "Hi, I'm Adam!")
T_DINO = ("Ciao, sono Dino!", "Hi, I'm Dino!")
T_CHIEDI = ("Hai visto la stella?", "Have you seen the star?")
T_ALBERO = ("L'albero di Natale!", "The Christmas tree!")
T_BABBO = ("Oh oh oh! Buon Natale!", "Ho ho ho! Merry Christmas!")
T_RENNA = ("Guardate in cielo!", "Look up in the sky!")
T_CONIGLIO = ("Io ho visto solo carote!", "I've only seen carrots!")
T_ORSO = ("Zzz... stavo dormendo!", "Zzz... I was sleeping!")


def tap(contenuto, frasi):
    return f'<g class="tap" data-say-it="{frasi[0]}" data-say-en="{frasi[1]}">{contenuto}</g>'


def scintille(punti):
    return "".join(
        f'<path d="M{x} {y - 16} L{x + 4} {y - 4} L{x + 16} {y} L{x + 4} {y + 4} L{x} {y + 16} L{x - 4} {y + 4} L{x - 16} {y} L{x - 4} {y - 4} Z" fill="#ffe066">'
        f'<animate attributeName="opacity" values="0;1;0" dur="1.4s" begin="{i * .25}s" repeatCount="indefinite"/></path>'
        for i, (x, y) in enumerate(punti))


def regali_da_contare(xs, y, s=1.0):
    colori = [("#e53935", "#ffd54a", "uno!", "one!"), ("#1e88e5", "#ffffff", "due!", "two!"), ("#43a047", "#e53935", "tre!", "three!")]
    return "".join(f'<g transform="translate({x} {y}) scale({s})">{tap(regalo(c, n), (it, en))}</g>'
                   for x, (c, n, it, en) in zip(xs, colori))


pagine = {}

pagine["p01"] = scena_neve("notte",
    piazza(500, 665, 1.1, albero(palline=True, stella=True, luci=True), tap=T_ALBERO)
    + piazza(250, 668, .95, adam_inverno("saluta"), tap=T_ADAM)
    + piazza(780, 658, .95, dino_inverno(), flip=True, tap=T_DINO), casa=True)

pagine["p02"] = scena_neve("giorno",
    piazza(480, 655, 1.3, dino(boccat="aperta"), tap=("Che cos'è? È freddo!", "What is it? It's cold!")), n_fiocchi=60)

pagine["p03"] = scena_neve("giorno",
    piazza(270, 668, 1, adam_inverno("giu"), tap=("Facciamo l'albero di Natale!", "Let's make a Christmas tree!"))
    + piazza(500, 668, .75, albero(), tap=T_ALBERO)
    + piazza(780, 658, 1, dino_inverno(), flip=True, tap=T_DINO))

pagine["p04"] = scena_neve("giorno",
    piazza(220, 668, .9, adam_inverno("indica"), tap=T_ADAM)
    + piazza(500, 668, 1.25, albero(palline=True), tap=None)
    + piazza(800, 658, .95, dino_inverno(), flip=True, tap=T_DINO))

pagine["p05"] = scena_neve("giorno",
    piazza(220, 668, .9, adam_inverno("su", boccat="o"), tap=("Dov'è la stella?", "Where is the star?"))
    + piazza(500, 668, 1.25, albero(palline=True, spazio_stella=True))
    + piazza(800, 658, .95, dino_inverno(boccat="o"), flip=True, tap=("Dov'è la stella?", "Where is the star?")))

pagine["p06"] = scena_neve("giorno",
    carota(150, 680, .9, -20) + carota(190, 684, .8, 15)
    + piazza(320, 668, 1.1, coniglio(), tap=T_CONIGLIO)
    + piazza(640, 670, .85, adam_inverno("indica"), flip=True, tap=T_CHIEDI)
    + piazza(860, 660, .85, dino_inverno(), flip=True, tap=T_DINO))

pagine["p07"] = scena_neve("giorno",
    '<path d="M120 680 Q140 470 330 460 Q520 470 540 680 Z" fill="#8a7f86"/><path d="M220 680 Q230 560 330 556 Q430 560 440 680 Z" fill="#3e3438"/>'
    '<path d="M120 680 Q140 470 330 460 Q520 470 540 680" stroke="#fff" stroke-width="16" fill="none" stroke-dasharray="0 0"/>'
    + piazza(330, 676, .85, orso(), tap=T_ORSO)
    + piazza(660, 670, .85, adam_inverno("indica"), flip=True, tap=T_CHIEDI)
    + piazza(870, 660, .85, dino_inverno(), flip=True, tap=T_DINO))

pagine["p08"] = scena_neve("giorno",
    piazza(330, 668, 1.05, renna(), tap=T_RENNA)
    + piazza(640, 670, .85, adam_inverno("su"), flip=True, tap=T_CHIEDI)
    + piazza(860, 660, .85, dino_inverno(), flip=True, tap=T_DINO))

pagine["p09"] = scena_neve("notte",
    '<g><g transform="translate(0 200) scale(.8)">'
    + tap(slitta(), ("Din don, din don!", "Ding dong, ding dong!"))
    + '</g><animateTransform attributeName="transform" type="translate" values="-450 60;1150 -60" dur="9s" repeatCount="indefinite"/></g>'
    + piazza(230, 668, .85, adam_inverno("su", boccat="o"), tap=("Una slitta!", "A sleigh!"))
    + piazza(520, 668, .95, albero(palline=True, spazio_stella=True), tap=T_ALBERO)
    + piazza(800, 658, .9, dino_inverno(boccat="o"), flip=True, tap=("Una slitta!", "A sleigh!")))

pagine["p10"] = scena_neve("notte",
    piazza(190, 668, .85, adam_inverno("saluta"), tap=T_ADAM)
    + piazza(380, 658, .8, dino_inverno(), tap=T_DINO)
    + piazza(600, 670, 1.05, babbo_natale(con_stella=True), tap=("Oh oh oh! Ecco la stella!", "Ho ho ho! Here is the star!"))
    + piazza(860, 666, .8, renna(), flip=True, tap=T_RENNA))

stella_volante = ('<g><g transform="translate(430 370)"><circle r="44" fill="url(#gStella)"/>' + stella_poly(0, 0, 28) + '</g>'
                  '<animateTransform attributeName="transform" type="translate" values="0 0;0 0;190 8" keyTimes="0;.4;1" dur="2.6s" fill="freeze"/></g>')
pagine["p11"] = scena_neve("notte",
    piazza(620, 668, 1.15, albero(palline=True), tap=T_ALBERO)
    + piazza(360, 658, 1.0, dino_inverno(), tap=("Forza Adam!", "Go Adam!"))
    + piazza(345, 540, .78, adam_inverno("su"), tap=("Mi allungo, mi allungo...", "I stretch, I stretch..."))
    + stella_volante)

pagine["p12"] = scena_neve("notte",
    piazza(500, 670, 1.35, albero(palline=True, stella=True, luci=True), tap=("Oooh!", "Oooh!"))
    + piazza(190, 668, .85, adam_inverno("su", boccat="o"), tap=("Oooh!", "Oooh!"))
    + piazza(820, 658, .85, dino_inverno(boccat="o"), flip=True, tap=("Oooh!", "Oooh!"))
    + scintille([(330, 260), (680, 240), (300, 420), (710, 400), (500, 130)]), casa=False)

pagine["p13"] = scena_neve("notte",
    piazza(380, 668, 1.15, albero(palline=True, stella=True, luci=True), tap=T_ALBERO)
    + regali_da_contare([570, 660, 750], 676, 1.0)
    + piazza(150, 668, .8, adam_inverno("indica"), tap=("Contiamo i regali!", "Let's count the presents!"))
    + piazza(900, 660, .75, dino_inverno(), flip=True, tap=T_DINO))

pagine["p14"] = scena_neve("notte",
    piazza(500, 600, .75, albero(palline=True, stella=True, luci=True), tap=T_ALBERO)
    + piazza(110, 672, .6, renna(), tap=T_RENNA)
    + piazza(240, 680, .65, coniglio(), tap=("Buon Natale!", "Merry Christmas!"))
    + piazza(370, 676, .78, adam_inverno("su"), tap=("Buon Natale!", "Merry Christmas!"))
    + piazza(560, 672, .75, dino_inverno(boccat="aperta"), tap=("Buon Natale!", "Merry Christmas!"))
    + piazza(730, 678, .62, orso(sveglio=True), tap=("Buon Natale!", "Merry Christmas!"))
    + piazza(880, 680, .75, babbo_natale(), flip=True, tap=T_BABBO), casa=False)

pagine["p15"] = scena_neve("notte",
    '<text x="500" y="330" text-anchor="middle" font-family="Arial Black,Arial" font-size="150" font-weight="900" fill="#fdf3b5" stroke="#16275a" stroke-width="6" paint-order="stroke">FINE</text>'
    + piazza(330, 668, .7, dino_inverno(occhi="chiusi"), tap=("Buonanotte!", "Good night!"))
    + piazza(640, 670, .85, albero(palline=True, stella=True, luci=True), tap=T_ALBERO), casa=False)

os.makedirs(OUT, exist_ok=True)
for nome, svg in pagine.items():
    open(os.path.join(OUT, nome + ".svg"), "w").write(svg)
open(os.path.join(OUT, "copertina.svg"), "w").write(pagine["p01"])
print("ok", len(pagine), "pagine")
