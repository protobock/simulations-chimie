"""Transforme outils/titrage-acide-base/donnees/modele_excel.xlsx (modèle de Pascal : colonnes V / pH + graphique
en nuage de points) en constante JS `XLT` (parties XML avec repères {{…}}) pour l'export Excel
de titrage-acide-base/index.html.

Usage : python3 outils/titrage-acide-base/extraire_modele_excel.py > /tmp/xlt.js, puis remplacer la ligne `const XLT=…;`.
Repères : {{SHEET}} nom de feuille, {{N}} dernière ligne, {{ROWS}} lignes, {{XC}}/{{YC}} caches du
graphique, {{TITLE}}, {{XT}} titre de l'axe x, {{XMAX}}/{{YMIN}}/{{YMAX}} bornes des axes.
"""
import json, re, zipfile, pathlib
z = zipfile.ZipFile(pathlib.Path(__file__).parent / 'donnees' / 'modele_excel.xlsx')
R = lambda p: z.read(p).decode('utf-8')
NOM = "CDT HClO exercice cours"
c = R('xl/charts/chart1.xml')
c = c.replace(f"'{NOM}'!", "'{{SHEET}}'!").replace("$A$2:$A$132", "$A$2:$A${{N}}").replace("$B$2:$B$132", "$B$2:$B${{N}}")
for ax, tok in (('xVal', 'XC'), ('yVal', 'YC')):
    c = re.sub(rf'(<c:{ax}><c:numRef><c:f>[^<]*</c:f><c:numCache><c:formatCode>General</c:formatCode>).*?(</c:numCache>)', rf'\1{{{{{tok}}}}}\2', c, flags=re.S)
c = c.replace("<a:t>Titrage  de 20,0 mL d'une solution de HClO par NaOH 0,0100 M</a:t>", "<a:t>{{TITLE}}</a:t>")
c = c.replace("<a:t>Volume de NaOH 0,0100 m [mL]</a:t>", "<a:t>{{XT}}</a:t>")
c = c.replace('<c:max val="45"/>', '{{XMAX}}').replace('<c:max val="12"/>', '{{YMAX}}').replace('<c:min val="4"/>', '{{YMIN}}')
w = re.sub(r'<mc:AlternateContent.*?</mc:AlternateContent>', '', R('xl/workbook.xml'), flags=re.S).replace(f'name="{NOM}"', 'name="{{SHEET}}"')
a = R('docProps/app.xml').replace(f'<vt:lpstr>{NOM}</vt:lpstr>', '<vt:lpstr>{{SHEET}}</vt:lpstr>')
sh = R('xl/worksheets/sheet1.xml')
head = re.sub(r'<dimension ref="[^"]*"/>', '<dimension ref="A1:B{{N}}"/>', sh[:sh.index('<sheetData>')])
head = re.sub(r' topLeftCell="[^"]*"', '', head); head = re.sub(r'<selection [^>]*/>', '', head)
f = {p: R(p) for p in z.namelist() if p not in ('xl/charts/chart1.xml', 'xl/workbook.xml', 'docProps/app.xml', 'xl/worksheets/sheet1.xml')}
f.update({'docProps/app.xml': a, 'xl/workbook.xml': w, 'xl/charts/chart1.xml': c,
          'xl/worksheets/sheet1.xml': head + '<sheetData>{{ROWS}}' + sh[sh.index('</sheetData>'):]})
print('const XLT=' + json.dumps(f, ensure_ascii=False, separators=(',', ':')) + ';')
