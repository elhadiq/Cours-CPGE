#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generateur du manuel Informatique MPSI/PCSI/TSI.

Pour chaque chapitre decrit dans tools/contenu/chNN.py :
  * injecte les sections de cours enrichies dans lecons/NN-*.html
    (en remplacant celles de meme titre, en ajoutant les nouvelles) ;
  * genere la fiche d'exercices exercices/NN-*.html ;
  * pose le bandeau de lien cours -> exercices.

Usage :  python3 tools/build.py [NN ...]
"""
from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent.parent
LECONS = ROOT / "lecons"
EXOS = ROOT / "exercices"
CONTENU = Path(__file__).resolve().parent / "contenu"

EXOS.mkdir(exist_ok=True)

HEAD = (
    '<!DOCTYPE html><html lang="fr"><head><meta charset="UTF-8">'
    '<meta name="viewport" content="width=device-width, initial-scale=1.0">'
    "<title>@TITLE@</title>"
    '<link rel="stylesheet" href="../assets/style.css">'
    '<link rel="icon" type="image/svg+xml" href="../assets/favicon.svg">'
    '<script src="../assets/theme.js"></script>'
    "<script>window.MathJax = { tex: { inlineMath: [['$','$'],['\\\\(','\\\\)']], "
    "displayMath: [['$$','$$'],['\\\\[','\\\\]']] }, svg: { fontCache: 'global' } };"
    "</script>"
    '<script id="MathJax-script" async '
    'src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-svg.js"></script></head><body>'
    '<header class="site-header"><div class="container">'
    '<div class="breadcrumb"><a href="../index.html">Informatique MPSI/PCSI/TSI</a> '
    "&middot; @CRUMB@</div>"
    '<span class="course-code">Programme officiel</span>'
    "</div></header>"
)

FOOTER = (
    '<footer class="site-footer"><strong>Informatique MPSI/PCSI/TSI</strong> '
    "&middot; Programme officiel"
    '<span class="footer-meta">Edition 2025-2026</span>'
    "</footer></body></html>"
)

DIFF_LABEL = {1: "Application", 2: "Entrainement", 3: "Approfondissement", 4: "Concours"}

# sentinelle : dans un module de contenu, ("Titre", KEEP) conserve la
# section deja presente dans la lecon au lieu de la reecrire.
KEEP = "@@KEEP@@"


# ----------------------------------------------------------------- utilitaires
def slug_of(n: int) -> Path:
    matches = sorted(LECONS.glob(f"{n:02d}-*.html"))
    if not matches:
        raise FileNotFoundError(f"Aucune lecon {n:02d}-*.html")
    return matches[0]


def load_module(n: int):
    path = CONTENU / f"ch{n:02d}.py"
    if not path.exists():
        return None
    spec = importlib.util.spec_from_file_location(f"ch{n:02d}", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def make_section(index: int, title: str, body: str) -> str:
    return (
        f'<section class="lesson-page">'
        f'<h2 class="lesson-page-title"><span class="num">{index}</span>'
        f"<span>{title}</span></h2>\n{body}\n</section>"
    )


# ------------------------------------------------------------------ injection
def inject_course(n: int, mod) -> int:
    """Reconstruit le corps de la lecon a partir de mod.SECTIONS."""
    path = slug_of(n)
    soup = BeautifulSoup(path.read_text(encoding="utf-8"), "html.parser")
    main = soup.find("main", class_="lesson-content")

    existing = {}
    for sec in main.find_all("section", class_="lesson-page"):
        spans = sec.select(".lesson-page-title span")
        key = spans[-1].get_text(strip=True) if spans else ""
        existing[key] = sec

    ordered, used = [], set()
    for title, body in mod.SECTIONS:
        if body == KEEP:
            sec = existing.get(title)
            if sec is None:
                raise KeyError(f"ch{n:02d} : section a conserver introuvable : {title!r}")
            ordered.append(("keep", title, sec))
            used.add(title)
        else:
            ordered.append(("new", title, body))
            used.add(title)

    html_parts = []
    for i, (kind, title, payload) in enumerate(ordered, start=1):
        if kind == "keep":
            num = payload.select_one(".lesson-page-title .num")
            if num:
                num.string = str(i)
            html_parts.append(str(payload))
        else:
            html_parts.append(make_section(i, title, payload))

    banner = (
        '<div class="exo-banner"><div><strong>Fiche d\'exercices &mdash; '
        f"chapitre {n}</strong>"
        "<span>Enonces gradues, du calcul d'application au niveau concours, "
        "avec corriges detailles.</span></div>"
        f'<a href="../exercices/{path.name}">Ouvrir la fiche &rarr;</a></div>'
    )

    main.clear()
    main.append(BeautifulSoup("\n\n".join(html_parts) + banner, "html.parser"))

    sub = soup.select_one(".lesson-hero .lesson-sub")
    if sub:
        k = len(ordered)
        sub.string = f"{k} sections de cours \u00b7 fiche d'exercices corrigee"

    path.write_text(str(soup), encoding="utf-8")
    return len(ordered)


# ------------------------------------------------------- fiche d'exercices
def build_exos(n: int, mod) -> int:
    lesson = slug_of(n)
    soup = BeautifulSoup(lesson.read_text(encoding="utf-8"), "html.parser")
    h1 = soup.select_one(".lesson-hero h1")
    label = soup.select_one(".lesson-hero .lesson-label")
    chap_title = h1.get_text(strip=True) if h1 else f"Chapitre {n}"
    part = label.get_text(strip=True) if label else ""

    out = [
        HEAD.replace(
            "@TITLE@", f"Exercices {n}. {chap_title} - Informatique MPSI/PCSI/TSI"
        ).replace("@CRUMB@", "Fiche d'exercices"),
        '<section class="lesson-hero"><div class="container">'
        f'<div class="lesson-label">{part} &middot; Fiche d\'exercices</div>'
        f"<h1>{chap_title}</h1>"
        f'<div class="lesson-sub">{len(mod.EXOS)} exercices corriges '
        "&middot; difficulte croissante</div></div></section>",
        '<main class="lesson-content">',
    ]

    if getattr(mod, "EXO_INTRO", None):
        out.append(mod.EXO_INTRO)

    for i, exo in enumerate(mod.EXOS, start=1):
        d = exo.get("diff", 1)
        out.append(
            f'<div class="exo"><div class="exo-head">'
            f'<span class="exo-num">Exercice {i}</span>'
            f'<strong>{exo["titre"]}</strong>'
            f'<span class="diff d{d}">{DIFF_LABEL[d]}</span></div>'
            f'{exo["enonce"]}'
            f'<details class="sol"><summary>Afficher le corrige</summary>'
            f'{exo["corrige"]}</details></div>'
        )

    out.append(
        '<div class="exo-banner"><div><strong>Retour au cours</strong>'
        f"<span>Chapitre {n} &mdash; {chap_title}</span></div>"
        f'<a href="../lecons/{lesson.name}">Relire le cours &rarr;</a></div>'
    )
    out.append("</main>")
    out.append(FOOTER)

    dest = EXOS / lesson.name
    dest.write_text("\n".join(out), encoding="utf-8")
    return len(mod.EXOS)


def main() -> None:
    wanted = [int(a) for a in sys.argv[1:]] or list(range(1, 24))
    for n in wanted:
        mod = load_module(n)
        if mod is None:
            print(f"   ch{n:02d} : pas de module de contenu, ignore")
            continue
        s = inject_course(n, mod)
        e = build_exos(n, mod)
        print(f"OK ch{n:02d} : {s} sections de cours, {e} exercices")


if __name__ == "__main__":
    main()
