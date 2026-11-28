#!/usr/bin/env python3
"""Génère les bannières du profil en SVG animé : ordinateur et mobile, thème clair et sombre.

Ce fichier contient aussi les briques communes à tous les visuels : couleurs, polices,
carreau d'azulejo et carreau « signature » de chaque projet. generer_visuels.py les importe.

Pourquoi un script plutôt qu'un SVG écrit à la main : la grille d'azulejos compte
une quarantaine de carreaux, chacun avec son propre délai d'animation. Les placer
à la main serait long et fragile ; ici on change un texte ou une couleur à un seul
endroit et on régénère tout.

Pourquoi deux bannières : sur téléphone, GitHub n'affiche le README que sur 300 px de
large environ. Une bannière de 1280 px réduite à 300 px donne un sous-titre de 5 px,
illisible. Le README choisit donc l'image selon la largeur de l'écran (balise <picture>).

Usage : python3 assets/generer_banniere.py
"""
from pathlib import Path

L, H = 1280, 320          # taille de la bannière ordinateur
T = 64                    # côté d'un carreau d'azulejo
COLS, ROWS = 8, 5
X0 = L - COLS * T         # la grille occupe les 8 dernières colonnes
ACCENT = (5, 2)           # le carreau « en cours de pose » (colonne, ligne)

THEMES = {
    "light": dict(fond="#f7f4ec", encre="#1d4f91", texte="#141b24", doux="#5b6672",
                  trait="#1d4f91", accent="#e8674a", papier_carreau="#fbf9f3"),
    "dark":  dict(fond="#0d1117", encre="#5b9be6", texte="#eef2f6", doux="#97a3af",
                  trait="#5b9be6", accent="#f08a6c", papier_carreau="#111824"),
}

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"

# Les textes de la bannière. La demande de stage est la ligne « tapée » : c'est ce qu'un
# recruteur doit lire dans les cinq premières secondes. À retirer une fois le stage trouvé.
SOUS_TITRE = "Student developer · building with AI agents"
DEMANDE = "open to a development internship · Portugal · Feb 2027"
DOMAINES = "apps · browser extensions · games · Claude Code workflows"

# Largeur d'un caractère de la ligne tapée en Menlo 18 px. Elle ne sert qu'à rythmer la frappe :
# chaque navigateur choisit sa propre police à chasse fixe (Safari prend SF Mono, plus large ;
# Windows prend Consolas, plus étroite), donc on ne peut pas s'y fier pour placer quoi que ce soit.
# C'est pour ça que le curseur est un caractère du texte (il suit la fin de la ligne, quelle que
# soit la police) et que la fenêtre qui dévoile le texte s'ouvre en entier une fois la frappe finie.
CHASSE = 10.85
LARGEUR_LIGNE = X0 - 10 - 98   # du début de la ligne tapée jusqu'au mur d'azulejos

# Chaque projet a son carreau signature : même cadre d'azulejo, motif central propre.
MOTIFS = {
    "rouages": "engrenage", "claude-code-workflows": "noeuds", "appmixer": "curseurs", "onzer": "vinyle",
    "gosaver": "relief", "lysto": "reprise", "pokerogue-bot": "neurones", "gridrunner": "grille",
}

# Où poser les carreaux des projets dans le mur (colonne, ligne) : hors du fondu de gauche.
# Le mur d'azulejos devient ainsi l'index des projets, pas un simple décor.
PLACES = {"rouages": (4, 1), "onzer": (5, 3), "gosaver": (6, 0), "gridrunner": (7, 2),
          "claude-code-workflows": (3, 3), "appmixer": (6, 4), "lysto": (7, 4), "pokerogue-bot": (5, 0)}


def echapper(s: str) -> str:
    """Remplace les caractères réservés du XML (& < >) pour pouvoir écrire le texte dans un SVG."""
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def carreau(c: dict, couleur: str) -> str:
    """Un carreau d'azulejo de T×T : quarts de cercle aux coins (ils forment des
    cercles complets avec les carreaux voisins), losange et fleur à quatre pétales."""
    m = T / 2
    return f'''
    <rect width="{T}" height="{T}" fill="{c['papier_carreau']}"/>
    <g fill="none" stroke="{couleur}" stroke-width="2">
      <path d="M0 18 A18 18 0 0 0 18 0"/><path d="M{T-18} 0 A18 18 0 0 0 {T} 18"/>
      <path d="M{T} {T-18} A18 18 0 0 0 {T-18} {T}"/><path d="M18 {T} A18 18 0 0 0 0 {T-18}"/>
      <path d="M{m} 6 L{T-6} {m} L{m} {T-6} L6 {m} Z" stroke-width="1.4" opacity="0.8"/>
    </g>
    <g fill="{couleur}">
      <ellipse cx="{m}" cy="{m-9}" rx="4.5" ry="8"/><ellipse cx="{m}" cy="{m+9}" rx="4.5" ry="8"/>
      <ellipse cx="{m-9}" cy="{m}" rx="8" ry="4.5"/><ellipse cx="{m+9}" cy="{m}" rx="8" ry="4.5"/>
      <circle cx="0" cy="0" r="5"/><circle cx="{T}" cy="0" r="5"/>
      <circle cx="{T}" cy="{T}" r="5"/><circle cx="0" cy="{T}" r="5"/>
    </g>
    <circle cx="{m}" cy="{m}" r="3.2" fill="{c['papier_carreau']}"/>
    <rect width="{T}" height="{T}" fill="none" stroke="{couleur}" stroke-opacity="0.18"/>'''


def motif(c: dict, nom: str) -> str:
    """Le dessin central d'un carreau de 64×64, au trait, avec une touche d'accent."""
    e, a, p = c["encre"], c["accent"], c["papier_carreau"]
    t = f'fill="none" stroke="{e}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"'
    if nom == "engrenage":
        dents = "".join(f'<rect x="29.5" y="12" width="5" height="7" rx="1" fill="{e}" transform="rotate({k * 45} 32 32)"/>'
                        for k in range(8))
        return dents + f'<circle cx="32" cy="32" r="12" {t}/><circle cx="32" cy="32" r="4.5" fill="{a}"/>'
    if nom == "curseurs":
        s = "".join(f'<line x1="{x}" y1="14" x2="{x}" y2="50" {t}/>' for x in (21, 32, 43))
        return s + "".join(f'<rect x="{x - 5.5}" y="{y - 3.5}" width="11" height="7" rx="3" fill="{a if k == 1 else e}"/>'
                           for k, (x, y) in enumerate([(21, 38), (32, 22), (43, 31)]))
    if nom == "vinyle":
        return (f'<circle cx="32" cy="32" r="17" {t}/><circle cx="32" cy="32" r="12" {t} stroke-opacity=".55"/>'
                f'<circle cx="32" cy="32" r="7" {t} stroke-opacity=".55"/><circle cx="32" cy="32" r="3" fill="{a}"/>'
                f'<path d="M45 14 L50 19" {t}/>')
    if nom == "relief":
        return (f'<path d="M14 36 C16 22 30 14 42 18 C52 22 52 38 44 46 C34 54 16 50 14 36 Z" {t}/>'
                f'<path d="M21 35 C22 26 31 21 39 24 C45 27 45 37 40 41 C33 46 22 43 21 35 Z" {t} stroke-opacity=".7"/>'
                f'<path d="M28 34 C28 30 32 28 35 29 C38 31 37 35 35 37 C32 39 28 37 28 34 Z" {t} stroke-opacity=".5"/>'
                f'<circle cx="33" cy="33" r="2.2" fill="{a}"/>')
    if nom == "reprise":
        return (f'<path d="M45 24 A15 15 0 1 0 47 34" {t}/><path d="M46 16 L46 25 L37 25" {t}/>'
                f'<path d="M28 25 L39 32 L28 39 Z" fill="{a}"/>')
    if nom == "neurones":
        couches = [[(16, 24), (16, 40)], [(32, 16), (32, 32), (32, 48)], [(48, 26), (48, 38)]]
        liens = "".join(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{e}" stroke-opacity=".45" stroke-width="1.3"/>'
                        for g, d in zip(couches, couches[1:]) for x1, y1 in g for x2, y2 in d)
        noeuds = "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="{a if (x, y) == (48, 26) else p}" stroke="{e}" stroke-width="2"/>'
                         for couche in couches for x, y in couche)
        return liens + noeuds
    if nom == "grille":
        g = "".join(f'<rect x="{15 + i * 9}" y="{15 + j * 9}" width="7" height="7" rx="1" fill="none" stroke="{e}" '
                    f'stroke-opacity=".5" stroke-width="1.3"/>' for i in range(4) for j in range(4))
        return g + f'<rect x="33" y="33" width="7" height="7" rx="1" fill="{a}"/><path d="M17 51 l4 -3 l-4 -3" {t}/>'
    # « noeuds » : un pôle relié à trois agents
    return (f'<line x1="32" y1="32" x2="17" y2="19" {t}/><line x1="32" y1="32" x2="47" y2="19" {t}/>'
            f'<line x1="32" y1="32" x2="32" y2="50" {t}/><circle cx="17" cy="19" r="4.5" fill="{p}" stroke="{e}" stroke-width="2"/>'
            f'<circle cx="47" cy="19" r="4.5" fill="{p}" stroke="{e}" stroke-width="2"/>'
            f'<circle cx="32" cy="50" r="4.5" fill="{p}" stroke="{e}" stroke-width="2"/><circle cx="32" cy="32" r="6" fill="{a}"/>')


def carreau_signature(c: dict, projet: str, x: float, y: float, taille: float, attributs: str = "") -> str:
    """Le cadre d'azulejo (sans la fleur) avec le motif du projet au centre.
    `attributs` reçoit la classe et le délai d'animation, différents selon le visuel."""
    e = c["encre"]
    cadre = (f'<rect width="64" height="64" fill="{c["papier_carreau"]}"/>'
             f'<g fill="none" stroke="{e}" stroke-width="1.6" stroke-opacity=".8">'
             f'<path d="M0 12 A12 12 0 0 0 12 0"/><path d="M52 0 A12 12 0 0 0 64 12"/>'
             f'<path d="M64 52 A12 12 0 0 0 52 64"/><path d="M12 64 A12 12 0 0 0 0 52"/>'
             f'<path d="M32 4 L60 32 L32 60 L4 32 Z" stroke-opacity=".22"/></g>'
             f'<g fill="{e}"><circle cx="0" cy="0" r="4"/><circle cx="64" cy="0" r="4"/>'
             f'<circle cx="64" cy="64" r="4"/><circle cx="0" cy="64" r="4"/></g>'
             f'<rect width="64" height="64" fill="none" stroke="{e}" stroke-opacity=".35"/>')
    return (f'<g{" " + attributs if attributs else ""}><g transform="translate({x} {y}) scale({taille / 64:.4f})">'
            f'{cadre}{motif(c, MOTIFS[projet])}</g></g>')


def style(largeur_frappe: float = 0, nb_caracteres: int = 1) -> str:
    """Les animations CSS d'une bannière. Tout s'arrête si le visiteur a demandé moins de
    mouvement (prefers-reduced-motion : le réglage système « réduire les animations »)."""
    return f"""
    .t {{ opacity: 0; transform-box: fill-box; transform-origin: center;
          animation: construire .7s cubic-bezier(.2,.8,.2,1) both, respirer 7s ease-in-out infinite; }}
    .t.accent {{ animation: construire .7s cubic-bezier(.2,.8,.2,1) both, clignoter 2.4s ease-in-out infinite; }}
    .t.projet {{ animation: construire .7s cubic-bezier(.2,.8,.2,1) both; }}
    @keyframes construire {{ from {{ opacity: 0; scale: .6; }} to {{ opacity: 1; scale: 1; }} }}
    @keyframes respirer {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: .55; }} }}
    @keyframes clignoter {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: .35; }} }}
    .frappe {{ animation: taper 2.4s steps({nb_caracteres}) 1.2s both, ouvrir .01s linear 3.6s forwards; }}
    @keyframes taper {{ from {{ width: 0; }} to {{ width: {largeur_frappe:.0f}px; }} }}
    @keyframes ouvrir {{ to {{ width: {LARGEUR_LIGNE}px; }} }}
    .curseur {{ animation: curseur 1s steps(1) infinite; }}
    @keyframes curseur {{ 50% {{ fill-opacity: 0; }} }}
    .apparaitre {{ animation: apparaitre .9s ease-out both; }}
    @keyframes apparaitre {{ from {{ opacity: 0; transform: translateY(8px); }} to {{ opacity: 1; transform: none; }} }}
    @media (prefers-reduced-motion: reduce) {{
      .t, .t.accent, .t.projet, .frappe, .curseur, .apparaitre {{ animation: none; opacity: 1; }}
      .frappe {{ width: {LARGEUR_LIGNE}px; }}
    }}"""


def description() -> str:
    """Le texte lu par les lecteurs d'écran à la place de l'image."""
    return f"Carlos Gameiro — {echapper(SOUS_TITRE)}. {echapper(DEMANDE.capitalize())}."


def banniere(c: dict) -> str:
    """Bannière ordinateur : le texte à gauche, le mur d'azulejos à droite."""
    places = {place: projet for projet, place in PLACES.items()}
    tuiles = []
    for col in range(COLS):
        for lig in range(ROWS):
            x, y = X0 + col * T, lig * T
            d = 0.25 + (col + lig) * 0.09          # vague diagonale de construction
            if (col, lig) in places:
                tuiles.append(carreau_signature(c, places[(col, lig)], x, y, T,
                                                f'class="t projet" style="animation-delay:{d + .5:.2f}s"'))
            elif (col, lig) == ACCENT:
                tuiles.append(f'<g class="t accent" style="animation-delay:{d + 0.6:.2f}s,{d + 1.6:.2f}s" '
                              f'transform="translate({x} {y})"><use href="#carreau-accent"/></g>')
            else:
                tuiles.append(f'<g class="t" style="animation-delay:{d:.2f}s,{d + 3:.2f}s" '
                              f'transform="translate({x} {y})"><use href="#carreau"/></g>')

    largeur = len(DEMANDE) * CHASSE
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {L} {H}" width="{L}" height="{H}" role="img"
     aria-label="{description()}">
  <style>{style(largeur, len(DEMANDE))}</style>
  <defs>
    <g id="carreau">{carreau(c, c['encre'])}</g>
    <g id="carreau-accent">{carreau(c, c['accent'])}</g>
    <linearGradient id="fondu" x1="0" x2="1">
      <stop offset="0" stop-color="{c['fond']}" stop-opacity="1"/>
      <stop offset="1" stop-color="{c['fond']}" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="clip-frappe"><rect class="frappe" x="98" y="196" height="30" width="0"/></clipPath>
    <clipPath id="arrondi"><rect width="{L}" height="{H}" rx="16"/></clipPath>
  </defs>

  <g clip-path="url(#arrondi)">
    <rect width="{L}" height="{H}" fill="{c['fond']}"/>
    {''.join(tuiles)}
    <rect x="{X0 - 10}" width="200" height="{H}" fill="url(#fondu)"/>
  </g>

  <g class="apparaitre">
    <text x="72" y="66" font-family="{MONO}" font-size="14" fill="{c['doux']}" letter-spacing="2">TOMAR · PORTUGAL</text>
    <text x="70" y="132" font-family="{SANS}" font-size="62" font-weight="800" fill="{c['texte']}" letter-spacing="-1.5">Carlos Gameiro</text>
    <text x="72" y="172" font-family="{SANS}" font-size="23" font-weight="600" fill="{c['encre']}">{echapper(SOUS_TITRE)}</text>
  </g>

  <text x="72" y="217" font-family="{MONO}" font-size="18" fill="{c['accent']}">&gt;</text>
  <g clip-path="url(#clip-frappe)">
    <text x="98" y="217" font-family="{MONO}" font-size="18" fill="{c['texte']}">{echapper(DEMANDE)}<tspan class="curseur" dx="3" fill="{c['accent']}">█</tspan></text>
  </g>
  <text x="72" y="252" font-family="{MONO}" font-size="15" fill="{c['doux']}" class="apparaitre" style="animation-delay:3.6s">{echapper(DOMAINES)}</text>
</svg>
'''


# Un SVG qui porte ses deux thèmes : on dessine la version claire et la version sombre dans le
# même fichier, et une règle CSS n'en affiche qu'une, selon le réglage clair/sombre de l'appareil.
#
# Pourquoi ne pas faire deux fichiers comme pour l'ordinateur : quand un visiteur connecté a forcé
# un thème dans ses réglages GitHub, GitHub réécrit les conditions des balises <source> qui
# parlent de thème, et il en efface la condition de largeur. Une condition « mobile ET sombre »
# devenait « toujours vrai » : ces visiteurs voyaient l'image mobile sur ordinateur. La condition
# du README pour le mobile ne parle donc plus que de largeur, et c'est l'image qui choisit son thème.
STYLE_DEUX_THEMES = """
    .sombre { display: none; }
    @media (prefers-color-scheme: dark) { .clair { display: none; } .sombre { display: inline; } }"""


def deux_themes(dessin) -> str:
    """Appelle `dessin(couleurs)` pour chaque thème et range chaque résultat dans son groupe."""
    return "".join(f'<g class="{classe}">{dessin(THEMES[theme])}</g>'
                   for classe, theme in (("clair", "light"), ("sombre", "dark")))


def _banniere_mobile(c: dict, l: int, h: int) -> str:
    """Le dessin de la bannière téléphone pour un thème."""
    t = l // len(MOTIFS)
    frise = "".join(carreau_signature(c, projet, i * t, h - t, t, f'class="t projet" style="animation-delay:{.3 + i * .09:.2f}s"')
                    for i, projet in enumerate(MOTIFS))
    debut, fin = "open to a development internship", "Portugal · from February 2027"
    return f'''
  <g clip-path="url(#arrondi)">
    <rect width="{l}" height="{h}" fill="{c['fond']}"/>
    {frise}
  </g>
  <g class="apparaitre">
    <text x="28" y="44" font-family="{MONO}" font-size="15" fill="{c['doux']}" letter-spacing="2">TOMAR · PORTUGAL</text>
    <text x="26" y="98" font-family="{SANS}" font-size="50" font-weight="800" fill="{c['texte']}" letter-spacing="-1.2">Carlos Gameiro</text>
    <text x="28" y="134" font-family="{SANS}" font-size="20.5" font-weight="600" fill="{c['encre']}">{echapper(SOUS_TITRE)}</text>
    <text x="28" y="172" font-family="{MONO}" font-size="17" fill="{c['texte']}"><tspan fill="{c['accent']}">&gt;</tspan> {echapper(debut)}</text>
    <text x="28" y="197" font-family="{MONO}" font-size="17" fill="{c['texte']}" xml:space="preserve">  {echapper(fin)}</text>
  </g>'''


def banniere_mobile() -> str:
    """Bannière téléphone, dessinée sur 480 px de large : affichée à 300 px environ, son plus
    petit texte reste à 11 px. Les huit carreaux des projets forment une frise en bas."""
    l, h = 480, 286
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {l} {h}" width="{l}" height="{h}" role="img"
     aria-label="{description()}">
  <style>{style()}{STYLE_DEUX_THEMES}</style>
  <defs><clipPath id="arrondi"><rect width="{l}" height="{h}" rx="18"/></clipPath></defs>
  {deux_themes(lambda c: _banniere_mobile(c, l, h))}
</svg>
'''


if __name__ == "__main__":
    ici = Path(__file__).parent
    for nom, couleurs in THEMES.items():
        (ici / f"banner-{nom}.svg").write_text(banniere(couleurs), encoding="utf-8")
        print(f"banner-{nom}.svg écrit")
    (ici / "banner-mobile.svg").write_text(banniere_mobile(), encoding="utf-8")
    print("banner-mobile.svg écrit")
