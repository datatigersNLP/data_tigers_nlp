#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import re, sys, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from md2tex import convert, inline, esc, TBL

if len(sys.argv) < 2:
    sys.exit("usage : python3 build.py <document.md>")
DOC = os.path.abspath(sys.argv[1])
SRC = DOC
OUT = os.path.splitext(DOC)[0] + ".tex"

# Bandeau de titre par document : (titre, sous-titre, surtitre)
BANDEAU = {
 "03_SUPPORT_REUNION_J2": ("Réunion de cadrage",
     "Projet NLP~2 \\textbullet{} M2 Data \\& IA \\textbullet{} FGES \\textemdash{} Université Catholique de Lille",
     "Jalon J2 \\textemdash{} 10 points"),
 "06_JOURNAL_USAGE_IA": ("Journal d'usage de l'IA",
     "Équipe Data Tigers \\textbullet{} NLP~2 \\textbullet{} M2 Data \\& IA \\textbullet{} FGES",
     "Ouvert le 18 septembre 2026, tenu jusqu'au 5 décembre 2026"),
 "05_RAPPORT_J2": ("Rapport de jalon J2",
     "Équipe Data Tigers \\textbullet{} NLP~2 \\textbullet{} M2 Data \\& IA \\textbullet{} FGES",
     "Année universitaire 2026-2027"),
 "RAPPORT_FINAL": ("Rapport du projet",
     "Équipe Data Tigers \\textbullet{} NLP~2 \\textbullet{} M2 Data \\& IA \\textbullet{} FGES",
     "Version finale du 5 décembre 2026"),
 "script_oral": ("Script oral de la soutenance",
     "Équipe Data Tigers \\textbullet{} NLP~2 \\textbullet{} M2 Data \\& IA \\textbullet{} FGES",
     "Soutenance du 30 novembre 2026 \\textemdash{} 8 minutes, démonstrations comprises"),
 "questions_reponses": ("Questions du jury",
     "Équipe Data Tigers \\textbullet{} NLP~2 \\textbullet{} M2 Data \\& IA \\textbullet{} FGES",
     "Réponses préparées \\textemdash{} environ 5 minutes de questions"),
}
SCR = os.path.dirname(os.path.abspath(__file__))
PRE = os.path.join(SCR, "preambule.tex")


def mesurer(chunks):
    """Mesure par XeLaTeX la largeur du plus large fragment insécable de chaque
    colonne, en-tête en gras et corps en romain, à la taille effective du tableau."""
    L = [r'\documentclass[11pt,a4paper]{article}', r'\usepackage{fontspec}',
         r'\usepackage[french]{babel}',
         r'\newfontfamily\tabfont{Inter-Regular.otf}[BoldFont=Inter-Bold.otf,'
         r'ItalicFont=Inter-Italic.otf,BoldItalicFont=Inter-BoldItalic.otf,Scale=0.94]',
         r'\setmonofont{FiraMono-Regular.otf}[BoldFont=FiraMono-Bold.otf,Scale=0.84]',
         r'\usepackage{pifont}\usepackage{fontawesome5}\usepackage{xcolor}',
         r'\newcommand{\okmark}{\ding{51}}\newcommand{\komark}{\ding{55}}',
         r'\newcommand{\warnmark}{\faExclamationTriangle}',
         r'\newcommand{\checkbox}{\ding{113}}\newcommand{\cutmark}{\ding{34}}',
         r'\newcommand{\starmark}{\ding{72}}\newcommand{\wipmark}{\faTools}',
         r'\newcommand{\code}[1]{{\ttfamily #1}}',
         r'\newlength{\W}\newlength{\M}', r'\begin{document}']
    for k, j, size, hdr, bod in chunks:
        L.append(r'\setlength{\M}{0pt}')
        for (txt, mono), gras in [(x, True) for x in hdr] + [(x, False) for x in bod]:
            # tout est mesuré en gras : borne supérieure sûre, car une cellule
            # du corps peut elle aussi être en gras (**...** dans le markdown).
            fonte = r'\ttfamily\bfseries' if mono else r'\tabfont\bfseries'
            body = fonte + '\\' + size + ' ' + esc(txt)
            L.append(r'\settowidth{\W}{%s}\ifdim\W>\M\setlength{\M}{\W}\fi' % body)
        L.append(r'\typeout{MW|%d|%d|\the\M}' % (k, j))
    L.append(r'\end{document}')
    probe = os.path.join(SCR, 'probe.tex')
    open(probe, 'w', encoding='utf-8').write('\n'.join(L))
    subprocess.run(['xelatex', '-interaction=nonstopmode', 'probe.tex'],
                   cwd=SCR, capture_output=True)
    out = {}
    for line in open(os.path.join(SCR, 'probe.log'), encoding='utf-8', errors='replace'):
        m = re.match(r'MW\|(\d+)\|(\d+)\|([\d.]+)pt', line.strip())
        if m: out[(int(m.group(1)), int(m.group(2)))] = float(m.group(3))
    return out

md = open(SRC, encoding='utf-8').read()
head, body = md.split('\n---\n', 1)
hl = head.split('\n')

titre_brut = hl[0].lstrip('# ').strip()
meta, quote, libres = [], [], []
for l in hl[1:]:
    s = l.strip()
    if not s: continue
    m = re.match(r'^\*\*([^*]+?)\*\*\s+(\S.*)$', s)
    if s.startswith('>'):
        quote.append(s[1:].lstrip())
    elif m and not s.endswith('.') or (m and len(m.group(1)) < 24 and not m.group(1).endswith('.')):
        meta.append((m.group(1), m.group(2)))
    else:
        libres.append(s)

ENTETE = {
 "03_SUPPORT_REUNION_J2": r"Réunion de cadrage \textbullet{} Projet NLP 2",
 "05_RAPPORT_J2":         r"Rapport de jalon J2 \textbullet{} Équipe Data Tigers",
 "06_JOURNAL_USAGE_IA":   r"Journal d'usage de l'IA \textbullet{} Équipe Data Tigers",
 "RAPPORT_FINAL":         r"Rapport du projet \textbullet{} Équipe Data Tigers",
 "script_oral":           r"Script oral \textbullet{} Équipe Data Tigers",
 "questions_reponses":    r"Questions du jury \textbullet{} Équipe Data Tigers",
}
# Noms des fichiers dans le dépôt : même bandeau et même en-tête que les noms de travail
for _depot, _travail in [("J2_rapport", "05_RAPPORT_J2"), ("JOURNAL_USAGE_IA", "06_JOURNAL_USAGE_IA")]:
    BANDEAU[_depot] = BANDEAU[_travail]
    ENTETE[_depot] = ENTETE[_travail]

# Couverture (#195) : page de garde à l'identité du site des volets A et B (fond papier, bandeau vert, tigre du logo)
COUVERTURE = {
 "RAPPORT_FINAL": {
   "surtitre": r"Projet NLP~2 \textbullet{} Master 2 Data \& IA \textbullet{} FGES, Université Catholique de Lille",
   "titre": r"Code du travail, en clair",
   "sous_titre": r"Rapport final du projet",
   "description": r"Recherche sémantique dans le navigateur (volet~A) et assistant local qui cite ses sources "
                  r"(volet~B), sur les fiches pratiques du ministère du Travail",
   "equipe": r"Équipe Data Tigers",
   "membres": r"Mahé BEGNIS \textbullet{} Remy RAYANE \textbullet{} Jibril BENSALEM \textbullet{} Vaneck DAGAR "
              r"\textbullet{} Maïmouna SIGNATE",
   "precisions": r"Enseignant : Adrian ROSARI \textbullet{} Version finale du 5 décembre 2026",
   "liens": [("Site du volet A", "https://datatigersnlp.github.io/data_tigers_nlp/"),
             ("Dépôt", "https://github.com/datatigersNLP/data_tigers_nlp")],
   "pied": (r"Data Tigers", r"Année universitaire 2026-2027"),
 },
}
# Documents remis à l'enseignant : accent vert du site plutôt que celui de la chaîne (#195)
ACCENT_SITE = {"RAPPORT_FINAL", "JOURNAL_USAGE_IA", "06_JOURNAL_USAGE_IA"}
LOGO_SVG = os.path.join(SCR, os.pardir, "charte", "logo", "logo-tigre.svg")

def tigre_tikz(cote_cm):
    """Le logo (#176), rectangle par rectangle, lu dans le SVG versionné (source unique : docs/charte/logo/tigre.py).
    Chaque pixel déborde de 1 % de son côté, pour qu'aucun liseré n'apparaisse à l'écran entre deux pixels voisins."""
    svg = open(LOGO_SVG, encoding="utf-8").read()
    u, e = cote_cm / 32, 0.01
    L, n = [r"\begin{tikzpicture}[x=%.5fcm,y=-%.5fcm]" % (u, u)], 0
    chemins = re.findall(r'<path fill="#([0-9A-Fa-f]{6})" d="([^"]+)"/>', svg)
    for couleur, d in chemins:
        rects = re.findall(r"M(\d+) (\d+)h(\d+)v(\d+)h-(\d+)z", d)
        if "".join("M%s %sh%sv%sh-%sz" % r for r in rects) != d:
            sys.exit("logo : un chemin du SVG n'est pas une suite de rectangles")
        L.append(r"\definecolor{px}{HTML}{%s}" % couleur.upper())
        for x, y, w, h, w2 in (tuple(map(int, r)) for r in rects):
            if w != w2:
                sys.exit("logo : rectangle mal formé")
            L.append(r"\fill[px] (%g,%g) rectangle (%g,%g);" % (x - e, y - e, x + w + e, y + h + e))
            n += 1
    if not chemins or n == 0:
        sys.exit("logo : aucun rectangle lu")
    L.append(r"\end{tikzpicture}")
    print(f"   logo : {len(chemins)} couleurs, {n} rectangles")
    return "\n".join(L)

def couverture(c):
    """Page de garde, sans numéro : fond papier et bandeau vert du site, logo, titre, équipe, liens cliquables."""
    liens = r" \\[3pt] ".join(
        r"%s : \href{%s}{\nolinkurl{%s}}" % (lab, url, re.sub(r"^https?://|/$", "", url)) for lab, url in c["liens"])
    gauche, droite = c["pied"]
    return "\n".join([
        r"\thispagestyle{empty}",
        r"\begin{tikzpicture}[remember picture,overlay]",
        r"\fill[papier] (current page.south west) rectangle (current page.north east);",
        r"\fill[marque] (current page.south west) rectangle ([yshift=1.5cm]current page.south east);",
        r"\fill[tigre] ([yshift=1.5cm]current page.south west) rectangle ([yshift=1.62cm]current page.south east);",
        r"\node[anchor=west,text=papier,font=\sffamily\small\bfseries] at ([xshift=2.1cm,yshift=0.75cm]current page.south west) {%s};" % gauche,
        r"\node[anchor=east,text=papier,font=\sffamily\small] at ([xshift=-2.1cm,yshift=0.75cm]current page.south east) {%s};" % droite,
        r"\end{tikzpicture}",
        r"\begingroup\centering\sffamily",
        r"{\small\color{gris} %s}\par" % c["surtitre"],
        r"\vspace{2.0cm}",
        tigre_tikz(7.8) + r"\par",
        r"\vspace{0.9cm}",
        r"{\fontsize{34}{40}\selectfont\bfseries\color{encre} %s}\par" % c["titre"],
        r"\vspace{0.3cm}",
        r"{\fontsize{16}{20}\selectfont\color{marque} %s}\par" % c["sous_titre"],
        r"\vspace{0.4cm}",
        r"\begin{minipage}{0.8\textwidth}\centering\normalsize\color{gris} %s\end{minipage}\par" % c["description"],
        r"\vfill",
        r"{\large\bfseries\color{encre} %s}\par\vspace{0.2cm}" % c["equipe"],
        r"{\small\color{encre} %s}\par\vspace{0.15cm}" % c["membres"],
        r"{\small\color{gris} %s}\par\vspace{0.45cm}" % c["precisions"],
        r"{\small %s}\par" % liens,
        r"\endgroup",
        r"\clearpage",
    ])

def texte_pdf(s):
    """Texte des métadonnées du PDF : sans balisage Markdown ni commande LaTeX, caractères spéciaux échappés."""
    for a, b in ((r"\textbullet{}", "-"), (r"\textemdash{}", "-"), (r"\&", "&"), ("~", " ")):
        s = s.replace(a, b)
    s = re.sub(r"[`*{}\\^$]", "", s)
    for c in "&%#_":
        s = s.replace(c, "\\" + c)
    return re.sub(r"\s+", " ", s).strip()

# Titre et sujet du PDF propres au document ; le préambule n'en fixe plus (avant le 04/11, tous les PDF portaient
# le titre de la réunion de cadrage du J2)
_nom = os.path.splitext(os.path.basename(DOC))[0]
_titre_pdf, _sujet_pdf, _ = BANDEAU.get(_nom, (titre_brut, "", ""))
T = []
T.append(r'\hypersetup{pdftitle={%s}, pdfsubject={%s}}'
         % (texte_pdf(_titre_pdf), texte_pdf(_sujet_pdf) or "Projet NLP 2, équipe Data Tigers"))
T.append(r'\renewcommand{\entetecourant}{%s}'
         % ENTETE.get(os.path.splitext(os.path.basename(DOC))[0], r"Projet NLP 2"))
if _nom in ACCENT_SITE:
    T.append(r'\definecolor{accent}{HTML}{17604A}')
T.append(r'\begin{document}')
if _nom in COUVERTURE:
    T.append(couverture(COUVERTURE[_nom]))
T.append(r'\thispagestyle{empty}')
T.append(r'\begingroup\sffamily')
T.append(r'{\color{accent}\rule{\textwidth}{2.6pt}}\par\vspace{13pt}')
_t, _st, _sur = BANDEAU.get(os.path.splitext(os.path.basename(DOC))[0],
                            (titre_brut, "", ""))
T.append(r'{\fontsize{27}{31}\selectfont\bfseries\color{encre} ' + _t + r'}\par\vspace{7pt}')
if _st: T.append(r'{\fontsize{13.5}{17}\selectfont\color{gris} ' + _st + r'}\par\vspace{5pt}')
if _sur: T.append(r'{\fontsize{11}{14}\selectfont\color{accent2}\bfseries ' + _sur + r'}\par\vspace{12pt}')
T.append(r'{\color{filet}\rule{\textwidth}{0.6pt}}\par\vspace{14pt}')
T.append(r'\endgroup')
# bloc méta
T.append(r'\begingroup\setlength{\parskip}{0pt}')
_lab = max((k for k, _ in meta), key=len, default="x")
T.append(r'\settowidth{\metalab}{\tabfont\bfseries ' + inline(_lab) + '}')
T.append(r'\begin{tabular}{@{}>{\tabfont\bfseries\color{accent}}l@{\hspace{16pt}}'
         r'p{\dimexpr\textwidth-\metalab-18pt\relax}@{}}')
for k, v in meta:
    T.append(inline(k) + ' & ' + inline(v) + r' \\[3.5pt]')
T.append(r'\end{tabular}\par\vspace{16pt}\endgroup')
for _p in libres:
    T.append(r'\begingroup\small\color{gris}' + inline(_p) + r'\par\endgroup\vspace{6pt}')
# encadré d'ouverture
if quote:
    T.append(r'\begin{callout}')
    T.append(inline(' '.join(quote)))
    T.append(r'\end{callout}')
T.append(r'\vspace{10pt}{\color{filet}\rule{\textwidth}{0.4pt}}\par\vspace{16pt}')
# avec une couverture, la table des matières a sa propre page : sous l'en-tête du rapport final, elle se coupait (#195)
if _nom in COUVERTURE:
    T.append(r'\clearpage')
T.append(r'\begingroup\setlength{\parskip}{0pt}\tableofcontents\endgroup')
T.append(r'\clearpage')
# passe 1 : collecte des fragments ; passe 2 : génération avec largeurs mesurées
TBL['k'] = 0; TBL['chunks'] = []; TBL['measured'] = None
convert(body)
mes = mesurer(TBL['chunks'])
print(f"   {len(mes)} colonnes mesurées par XeLaTeX")
TBL['k'] = 0; TBL['measured'] = mes
T.append(convert(body))
T.append(r'\end{document}')

tex = open(PRE, encoding='utf-8').read() + '\n' + '\n'.join(T) + '\n'
open(OUT, 'w', encoding='utf-8').write(tex)
print(f"[OK] {OUT}\n   {len(tex)} caractères, {tex.count(chr(10))} lignes")
