#!/usr/bin/env python3
"""Génère les visuels du profil, en thème clair et sombre, dans le style de la bannière :
  - methode.svg         : la méthode de travail comme une architecture (fiches, terminal, pont MCP, contrôles) ;
  - methode-mobile.svg  : la même méthode en six étapes empilées, lisible sur un téléphone ;
  - tuiles/*.svg        : le carreau signature d'un projet, seul, qui sert de puce dans la liste du README.

Pourquoi des SVG générés : GitHub n'autorise ni CSS ni JavaScript dans un README, mais il
affiche les images SVG, animations CSS comprises.

Pourquoi le texte des projets n'est plus dans des cartes SVG : sur téléphone, GitHub réduit
chaque image à la largeur de l'écran, et un texte dessiné dans une image tombait à 4 ou 5 px.
Le texte vit maintenant dans le README (Markdown), les images ne portent plus que du dessin,
sauf le schéma, qui a donc une version mobile à part.

Usage : python3 assets/generer_visuels.py
"""
from pathlib import Path

from generer_banniere import MONO, SANS, THEMES, carreau, carreau_signature, echapper

ICI = Path(__file__).parent
T = 64  # côté du carreau d'origine ; on le met à l'échelle avec transform="scale()"

STYLE_COMMUN = """
    .t { opacity: 0; transform-box: fill-box; transform-origin: center;
         animation: construire .7s cubic-bezier(.2,.8,.2,1) both; }
    @keyframes construire { from { opacity: 0; scale: .6; } to { opacity: 1; scale: 1; } }
    @media (prefers-reduced-motion: reduce) { .t { animation: none; opacity: 1; } }"""


def tuile(c: dict, x: float, y: float, taille: float, accent: bool = False, delai: float | None = None) -> str:
    """Un carreau mis à l'échelle et posé en (x, y) ; délai d'apparition optionnel."""
    anim = f' class="t" style="animation-delay:{delai:.2f}s"' if delai is not None else ""
    ref = "#carreau-accent" if accent else "#carreau"
    return (f'<g{anim}><g transform="translate({x:.1f} {y:.1f}) scale({taille / T:.4f})">'
            f'<use href="{ref}"/></g></g>')


def defs(c: dict) -> str:
    return (f'<g id="carreau">{carreau(c, c["encre"])}</g>'
            f'<g id="carreau-accent">{carreau(c, c["accent"])}</g>')


# ---------- Méthode de travail ----------
# Chaque étape a sa propre forme (fiche, fenêtre, pile de documents, terminal, pont MCP, chaîne de
# contrôle) et montre les vrais outils : le schéma doit se lire comme une architecture, pas comme une frise.
TERMINAL = {
    "light": dict(fond="#18202b", texte="#dfe7f0", doux="#8a97a6"),
    "dark": dict(fond="#05080c", texte="#dfe7f0", doux="#7d8996"),
}


def _t(x, y, s, taille=14, couleur="#000", police=SANS, gras=False, ancre=None, extra=""):
    """Un texte SVG ; les caractères spéciaux XML sont échappés."""
    s = echapper(s)
    g = ' font-weight="700"' if gras else ""
    a = f' text-anchor="{ancre}"' if ancre else ""
    return f'<text x="{x}" y="{y}" font-family="{police}" font-size="{taille}" fill="{couleur}"{g}{a}{extra}>{s}</text>'


def _puce(c, x, y, l, texte):
    """Une étiquette de fichier ou de concept, façon puce de code."""
    return (f'<rect x="{x}" y="{y}" width="{l}" height="26" rx="6" fill="{c["encre"]}" fill-opacity=".08" '
            f'stroke="{c["encre"]}" stroke-opacity=".35"/>' + _t(x + l / 2, y + 17.5, texte, 13, c["encre"], MONO, ancre="middle"))


def _icone(c, nom, x, y):
    """Petites icônes au trait (30×30) de la chaîne de contrôle."""
    e, a = c["encre"], c["accent"]
    trait = f'fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"'
    if nom == "diff":
        return (f'<rect x="{x + 1}" y="{y + 1}" width="28" height="28" rx="5" stroke="{e}" {trait}/>'
                f'<path d="M{x + 8} {y + 11} h14 M{x + 15} {y + 4.5} v13" stroke="{e}" {trait}/>'
                f'<path d="M{x + 8} {y + 22} h14" stroke="{a}" {trait}/>')
    if nom == "tests":
        return (f'<rect x="{x + 1}" y="{y + 1}" width="28" height="28" rx="5" stroke="{e}" {trait}/>'
                f'<path d="M{x + 8} {y + 15} l5 5 l9 -10" stroke="{e}" {trait}/>')
    if nom == "revue":
        return (f'<path d="M{x + 3} {y + 8} C{x + 15} {y + 8} {x + 13} {y + 22} {x + 25} {y + 22} '
                f'M{x + 3} {y + 22} C{x + 15} {y + 22} {x + 13} {y + 8} {x + 25} {y + 8}" stroke="{e}" {trait}/>'
                f'<path d="M{x + 21} {y + 4} l4 4 l-4 4 M{x + 21} {y + 18} l4 4 l-4 4" stroke="{e}" {trait}/>')
    if nom == "bouclier":
        return (f'<path d="M{x + 15} {y + 2} L{x + 26} {y + 6} V{y + 14} C{x + 26} {y + 21} {x + 21} {y + 26} {x + 15} {y + 28} '
                f'C{x + 9} {y + 26} {x + 4} {y + 21} {x + 4} {y + 14} V{y + 6} Z" stroke="{e}" {trait}/>'
                f'<path d="M{x + 10} {y + 15} l3.5 3.5 l6.5 -7" stroke="{e}" {trait}/>')
    # cadenas : la seule porte qui ne s'ouvre qu'avec mon accord
    return (f'<rect x="{x + 5}" y="{y + 13}" width="20" height="15" rx="3" stroke="{a}" {trait}/>'
            f'<path d="M{x + 10} {y + 13} V{y + 9} a5 5 0 0 1 10 0 V{y + 13}" stroke="{a}" {trait}/>'
            f'<circle cx="{x + 15}" cy="{y + 20}" r="1.8" fill="{a}"/>')


def methode(c: dict, theme: str = "light") -> str:
    L, H = 1100, 500
    term = TERMINAL[theme]
    e, d, tx, a, p = c["encre"], c["doux"], c["texte"], c["accent"], c["papier_carreau"]
    m = []

    # Numéros d'étape, en petites capitales d'accent.
    for x, y, s, ancre in [(20, 28, "01  SPEC", None), (270, 28, "02  LEAD", None), (610, 28, "03  BRIEF", None),
                           (840, 28, "04  BUILD", None), (1080, 366, "05  VERIFY", "end"), (20, 366, "06  SHIP", None)]:
        m.append(_t(x, y, s, 12.5, a, MONO, ancre=ancre, extra=' letter-spacing="1.5"'))

    # 01 — Moi : une fiche au coin plié.
    m.append(f'<path d="M20 40 H200 L220 60 V240 H20 Z" fill="{p}" stroke="{e}" stroke-opacity=".45" stroke-width="1.5"/>'
             f'<path d="M200 40 V60 H220" fill="none" stroke="{e}" stroke-opacity=".45" stroke-width="1.5"/>')
    m.append(_t(40, 82, "Me", 21, tx, gras=True))
    m += [_t(40, 112, "goal, scope, constraints", 14, d), _t(40, 140, "roadmap.md", 13.5, e, MONO),
          _t(40, 168, "decisions", 14, d), _t(40, 194, "playtests & sign-off", 14, d)]

    # 02 — Claude Code : une fenêtre d'application, avec ce qui le pilote.
    m.append(f'<rect x="270" y="40" width="290" height="200" rx="10" fill="{p}" stroke="{e}" stroke-opacity=".55" stroke-width="1.5"/>'
             f'<path d="M271 74 V50 a9 9 0 0 1 9 -9 H550 a9 9 0 0 1 9 9 V74 Z" fill="{e}" fill-opacity=".1"/>'
             f'<line x1="270" y1="74" x2="560" y2="74" stroke="{e}" stroke-opacity=".35"/>')
    for i, op in enumerate((1, .5, .3)):
        m.append(f'<circle cx="{288 + i * 14}" cy="57" r="4.5" fill="{a if i == 0 else e}" fill-opacity="{op}"/>')
    m.append(_t(332, 62, "claude-code · lead agent", 13, tx, MONO))
    m.append(tuile(c, 528, 44, 26, accent=True, delai=0.3))
    m += [_puce(c, 286, 88, 124, "CLAUDE.md"), _puce(c, 420, 88, 124, "skills"),
          _puce(c, 286, 122, 124, "hooks"), _puce(c, 420, 122, 124, "subagents"),
          _puce(c, 286, 156, 258, "architecture · contracts"), _puce(c, 286, 190, 258, "historique_prompts.md")]

    # 03 — Les fiches : une pile de documents d'une page.
    for dx in (16, 8):
        m.append(f'<rect x="{610 + dx}" y="{64 - dx}" width="170" height="160" rx="6" fill="{p}" stroke="{e}" stroke-opacity=".3"/>')
    m.append(f'<rect x="610" y="64" width="170" height="160" rx="6" fill="{p}" stroke="{e}" stroke-opacity=".55" stroke-width="1.5"/>')
    m.append(_t(626, 90, "tasks/T07.md", 13.5, tx, MONO, gras=True))
    m.append(f'<line x1="626" y1="100" x2="764" y2="100" stroke="{e}" stroke-opacity=".25"/>')
    m.append(f'<rect class="scan" x="616" y="109" width="158" height="30" rx="4" fill="{a}" fill-opacity=".14"/>')
    for k, (titre, barre) in enumerate([("## Allowed files", 110), ("## Contract", 90), ("## Done when", 120)]):
        m.append(_t(626, 124 + k * 34, titre, 12.5, e, MONO))
        m.append(f'<rect x="636" y="{132 + k * 34}" width="{barre}" height="4" rx="2" fill="{d}" fill-opacity=".3"/>')
    m.append(_t(695, 246, "one page max", 13, d, ancre="middle"))

    # 04a — Codex : un terminal, avec son bac à sable.
    m.append(f'<rect x="840" y="40" width="240" height="124" rx="10" fill="{term["fond"]}" stroke="{e}" stroke-opacity=".5"/>')
    for i, op in enumerate((1, .45, .3)):
        m.append(f'<circle cx="{857 + i * 13}" cy="56" r="4" fill="{a if i == 0 else term["doux"]}" fill-opacity="{op}"/>')
    m.append(_t(1066, 60, "codex", 12, term["doux"], MONO, ancre="end"))
    # textLength impose la largeur du texte : le curseur tombe juste quelle que soit la police du système.
    m.append(f'<text x="854" y="88" font-family="{MONO}" font-size="13" fill="{term["texte"]}" textLength="180" '
             f'lengthAdjust="spacing"><tspan fill="{a}">$</tspan> codex_bridge.sh write</text>')
    m.append(f'<rect class="curseur" x="1043" y="77" width="8" height="14" fill="{term["texte"]}"/>')
    m += [_t(854, 110, "sandbox: workspace-write", 13, term["doux"], MONO),
          _t(854, 131, "network: off · MCP: off", 13, term["doux"], MONO),
          _t(854, 152, "scope check → exit 3", 13, a, MONO)]

    # 04b — Gemini : un pont MCP vers Antigravity et ses outils 3D.
    m.append(f'<rect x="840" y="188" width="240" height="124" rx="10" fill="{p}" stroke="{e}" stroke-opacity=".55" '
             f'stroke-width="1.5" stroke-dasharray="7 4"/>')
    m.append(_t(856, 213, "gemini · antigravity", 12.5, d, MONO))
    m.append(f'<g stroke="{e}" stroke-width="1.6" fill="{p}"><line x1="1042" y1="214" x2="1058" y2="202"/>'
             f'<line x1="1042" y1="214" x2="1060" y2="222"/><circle cx="1042" cy="214" r="4"/>'
             f'<circle cx="1058" cy="202" r="3.5"/><circle cx="1060" cy="222" r="3.5"/></g>')
    m += [f'<text x="856" y="242" font-family="{MONO}" font-size="13" fill="{e}">agy-bridge <tspan fill="{d}">(MCP)</tspan></text>',
          _t(856, 266, "Blender MCP · Hyper3D", 13, e, MONO),
          _t(856, 292, "art · UI · assets/ only", 13.5, d)]

    # Flux entre les étapes : tirets qui avancent, flèche en bout de ligne.
    trait = f'fill="none" stroke="{e}" stroke-width="2" stroke-dasharray="5 6" stroke-linecap="round" marker-end="url(#fleche)"'
    for chemin in ["M223 140 H264", "M563 140 H604", "M783 118 C812 118 808 102 834 102",
                   "M783 162 C812 162 808 250 834 250", "M960 315 V372", "M1082 102 H1093 V420 H1086"]:
        m.append(f'<path class="flux" d="{chemin}" {trait}/>')

    # 05 → 06 — La chaîne de contrôle, lue de droite à gauche, jusqu'au commit verrouillé.
    m.append(f'<rect x="20" y="380" width="1060" height="100" rx="12" fill="{e}" fill-opacity=".05" stroke="{e}" stroke-opacity=".35"/>')
    m.append(f'<path class="flux" d="M1050 462 H52" {trait}/>')
    etapes = [("diff", "git diff", "only allowed files"), ("tests", "tests", "must stay green"),
              ("revue", "cross-review", "reviewer ≠ producer"), ("bouclier", "secret-guard", "hook on every commit"),
              ("cadenas", "commit", "only with my OK")]
    for k, (icone, titre, sous) in enumerate(etapes):
        x0 = 890 - k * 212
        m.append(f'<circle class="verif" style="animation-delay:{1 + k * 0.6:.1f}s" cx="{x0 + 15}" cy="{415}" r="21" '
                 f'fill="{a}" fill-opacity=".16"/>')
        m.append(_icone(c, icone, x0, 400))
        m.append(_t(x0 + 42, 411, titre, 15.5, a if icone == "cadenas" else tx, gras=True))
        m.append(_t(x0 + 42, 431, sous, 12, d, MONO))

    # Retour à moi : après le commit, je teste et je décide de l'étape suivante.
    m.append(f'<path class="flux" d="M90 378 V250" {trait}/>')
    m.append(_t(102, 318, "playtest → next step", 12, d, MONO))

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {L} {H}" width="{L}" height="{H}" role="img"
     aria-label="How I work: I write the spec and roadmap. Claude Code leads, driven by CLAUDE.md, skills, hooks and subagents, and writes one-page briefs with allowed files, a contract and a definition of done. Codex builds in a sandboxed terminal through a bridge script with a scope check; Gemini works through the agy-bridge MCP server with Blender and Hyper3D. Every change goes through git diff, tests, cross-review where the reviewer is never the producer, and a secret-guard hook, and nothing is committed without my OK.">
  <style>{STYLE_COMMUN}
    .flux {{ animation: couler 1.1s linear infinite; }}
    @keyframes couler {{ to {{ stroke-dashoffset: -22; }} }}
    .curseur {{ animation: clignoter 1s steps(1) infinite; }}
    @keyframes clignoter {{ 50% {{ opacity: 0; }} }}
    .scan {{ animation: scanner 3s ease-in-out infinite; }}
    @keyframes scanner {{ 0%, 100% {{ opacity: .25; }} 50% {{ opacity: 1; }} }}
    .verif {{ opacity: 0; animation: verifier 3.6s ease-in-out infinite; }}
    @keyframes verifier {{ 0% {{ opacity: 0; }} 8% {{ opacity: 1; }} 24% {{ opacity: 0; }} 100% {{ opacity: 0; }} }}
    @media (prefers-reduced-motion: reduce) {{ .flux, .curseur, .scan, .verif {{ animation: none; }} }}
  </style>
  <defs>{defs(c)}
    <marker id="fleche" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M1 1 L8 5 L1 9" fill="none" stroke="{e}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>
    </marker>
  </defs>
  {''.join(m)}
</svg>
'''




# ---------- Méthode de travail, version téléphone ----------
# (numéro, étiquette, titre, lignes de détail) : les mêmes six étapes que le grand schéma.
ETAPES = [
    ("01", "SPEC", "Me", ["goal, scope, constraints", "roadmap.md · playtests · sign-off"]),
    ("02", "LEAD", "Claude Code", ["architecture and contracts", "CLAUDE.md · skills · hooks · subagents"]),
    ("03", "BRIEF", "One-page task brief", ["allowed files · contract · done when"]),
    ("04", "BUILD", "Codex + Gemini, in parallel", ["Codex: sandbox, no network, scope check", "Gemini: MCP bridge, assets/ only"]),
    ("05", "VERIFY", "Four gates", ["git diff · tests stay green", "cross-review · secret-guard hook"]),
    ("06", "SHIP", "Commit, only with my OK", ["then I playtest and pick the next step"]),
]


def methode_mobile(c: dict) -> str:
    """Six étapes empilées, dessinées sur 480 px de large : affiché à 300 px environ sur un
    téléphone, le plus petit texte reste à 10-11 px (le grand schéma tomberait à 3,6 px)."""
    L, pas, haut = 480, 122, 20
    H = haut + pas * len(ETAPES) + 6
    e, d, tx, a, p = c["encre"], c["doux"], c["texte"], c["accent"], c["papier_carreau"]
    # Le fil qui relie les étapes : des tirets qui descendent.
    m = [f'<path class="flux" d="M40 {haut + 30} V{H - 70}" fill="none" stroke="{e}" stroke-width="2.2" '
         f'stroke-dasharray="5 7" stroke-linecap="round"/>']
    for k, (numero, etiquette, titre, lignes) in enumerate(ETAPES):
        y = haut + k * pas
        derniere = k == len(ETAPES) - 1          # le commit, seule étape en couleur d'accent
        couleur = a if derniere else e
        m.append(f'<rect x="76" y="{y}" width="{L - 88}" height="{pas - 16}" rx="12" fill="{p}" stroke="{couleur}" '
                 f'stroke-opacity="{.7 if derniere else .32}" stroke-width="1.5"/>')
        m.append(f'<circle class="verif" style="animation-delay:{k * .7:.1f}s" cx="40" cy="{y + 30}" r="25" fill="{a}" fill-opacity=".18"/>')
        m.append(f'<circle cx="40" cy="{y + 30}" r="19" fill="{p}" stroke="{couleur}" stroke-width="2"/>')
        m.append(_t(40, y + 36, numero, 16, couleur, MONO, gras=True, ancre="middle"))
        m.append(_t(94, y + 26, etiquette, 14.5, a, MONO, extra=' letter-spacing="1.6"'))
        m.append(_t(94, y + 53, titre, 21, tx, gras=True))
        m += [_t(94, y + 76 + j * 21, ligne, 16.5, d) for j, ligne in enumerate(lignes)]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {L} {H}" width="{L}" height="{H}" role="img"
     aria-label="How I work, in six steps: I write the spec; Claude Code leads; it writes one-page briefs; Codex and Gemini build in parallel; every change passes git diff, tests, cross-review and a secret-guard hook; nothing is committed without my OK.">
  <style>
    .flux {{ animation: couler 1.2s linear infinite; }}
    @keyframes couler {{ to {{ stroke-dashoffset: -24; }} }}
    .verif {{ opacity: 0; animation: verifier 4.2s ease-in-out infinite; }}
    @keyframes verifier {{ 0% {{ opacity: 0; }} 8% {{ opacity: 1; }} 24% {{ opacity: 0; }} 100% {{ opacity: 0; }} }}
    @media (prefers-reduced-motion: reduce) {{ .flux, .verif {{ animation: none; }} }}
  </style>
  {''.join(m)}
</svg>
'''


# ---------- Puces de la liste de projets ----------
# Les projets cités en une ligne dans le README : leur carreau signature sert de puce.
PUCES = ["claude-code-workflows", "appmixer", "lysto", "pokerogue-bot"]


def puce(c: dict, projet: str) -> str:
    """Le carreau signature seul, sans animation. La marge de 5 laisse la place aux pastilles des coins."""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-5 -5 74 74" width="74" height="74" role="img" aria-label="">'
            f'{carreau_signature(c, projet, 0, 0, 64)}</svg>\n')


if __name__ == "__main__":
    (ICI / "tuiles").mkdir(exist_ok=True)
    for theme, c in THEMES.items():
        (ICI / f"methode-{theme}.svg").write_text(methode(c, theme), encoding="utf-8")
        (ICI / f"methode-mobile-{theme}.svg").write_text(methode_mobile(c), encoding="utf-8")
        for projet in PUCES:
            (ICI / "tuiles" / f"{projet}-{theme}.svg").write_text(puce(c, projet), encoding="utf-8")
    print("visuels écrits")
