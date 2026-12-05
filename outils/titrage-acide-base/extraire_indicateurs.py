"""Relève les couleurs et zones de virage des indicateurs sur le tableau
outils/titrage-acide-base/donnees/indicateurs.gif (fourni par Pascal Truan) et écrit outils/titrage-acide-base/donnees/indicateurs.json.

Usage : python3 outils/titrage-acide-base/extraire_indicateurs.py
Le résultat (constante IND) est à recopier dans titrage/index.html.
"""
import json, pathlib
from PIL import Image

ici = pathlib.Path(__file__).parent
im = Image.open(ici / 'donnees' / 'indicateurs.gif').convert('RGB')
noms = ['Violet de méthyle', 'Bleu de thymol', 'Rouge congo', 'Méthylorange', 'Vert de bromocrésol',
        'Rouge de méthyle', 'Alizarine', 'Bleu de bromothymol', 'Rouge de phénol', 'Phénolphtaléine',
        'Thymolphtaléine', "Jaune d'alizarine", "Carmin d'indigo"]
# lignes (haut, bas) de chaque barre ; pH 0 à x=4, pH 14 à x=527
barres = [(18, 41), (78, 101), (138, 161), (198, 220), (257, 279), (312, 334), (372, 394),
          (432, 454), (492, 514), (544, 567), (604, 626), (664, 686), (724, 746)]
res = {}
for nom, (a, b) in zip(noms, barres):
    rgb = []
    for i in range(141):                      # pH 0,0 à 14,0 par pas de 0,1
        xc = 4 + i / 10 / 14 * 523
        px = [im.getpixel((x, y)) for x in range(int(xc) - 3, int(xc) + 4) if 4 <= x <= 527
              for y in range(a + 2, b - 1)]
        rgb.append(tuple(round(sum(p[k] for p in px) / len(px)) for k in range(3)))
    rgb[140] = rgb[139]                       # le bord droit touche le cadre
    # zones de virage : indices où la couleur change, regroupés
    ch = [i for i in range(1, 141) if sum(abs(rgb[i][k] - rgb[i - 1][k]) for k in range(3)) > 12]
    zones = []
    for i in ch:
        if zones and i - zones[-1][1] <= 4: zones[-1][1] = i
        else: zones.append([i, i])
    res[nom] = {'c': ''.join('%02x%02x%02x' % c for c in rgb), 'z': [[(x - 1) / 10, y / 10] for x, y in zones]}
(ici / 'donnees' / 'indicateurs.json').write_text(json.dumps(res, ensure_ascii=False, separators=(',', ':')))
for n, v in res.items(): print(n, v['z'])
