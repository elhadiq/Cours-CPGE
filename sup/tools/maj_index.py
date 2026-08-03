#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Met a jour index.html :
  * ajoute a chaque carte de chapitre un bouton vers sa fiche d'exercices ;
  * met a jour le sous-titre (nombre de sections et d'exercices) ;
  * ajoute une section « Fiches d'exercices » recapitulative.

Usage :  python3 tools/maj_index.py
"""
from __future__ import annotations

import re
from pathlib import Path

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "index.html"
LECONS = ROOT / "lecons"
EXOS = ROOT / "exercices"


def stats(path: Path) -> tuple[int, int]:
    soup = BeautifulSoup(path.read_text(encoding="utf-8"), "html.parser")
    return (len(soup.find_all("section", class_="lesson-page")),
            len(soup.find_all("div", class_="exo")))


def main() -> None:
    soup = BeautifulSoup(INDEX.read_text(encoding="utf-8"), "html.parser")
    modifiees = 0

    for carte in soup.find_all("div", class_="seq-card"):
        lien = carte.find("a", href=re.compile(r"lecons/"))
        if lien is None:
            continue
        nom = lien["href"].split("/")[-1]
        lecon, exo = LECONS / nom, EXOS / nom
        if not lecon.exists():
            continue

        n_sections, _ = stats(lecon)
        n_exos = stats(exo)[1] if exo.exists() else 0

        # sous-titre
        topics = carte.find("p", class_="seq-topics")
        if topics:
            topics.string = (f"{n_sections} sections de cours"
                             + (f" · {n_exos} exercices corriges" if n_exos else ""))

        # bouton vers la fiche d'exercices
        actions = carte.find("div", class_="seq-actions")
        if actions is not None and exo.exists():
            deja = any("exercices/" in (a.get("href") or "")
                       for a in actions.find_all("a"))
            if not deja:
                b = soup.new_tag("a", href=f"exercices/{nom}")
                b["class"] = "btn"
                b.string = "Exercices"
                actions.append(b)
                modifiees += 1

    # sous-titre general du hero
    sub = soup.select_one(".hero .subtitle")
    if sub:
        sub.string = ("Algorithmique · Python · Calcul scientifique · "
                      "Structures de donnees")

    # section recapitulative des fiches d'exercices
    if not soup.find("div", id="fiches-exercices"):
        pied = soup.find("footer", class_="site-footer")
        bloc = soup.new_tag("section")
        bloc["class"] = "section"
        bloc["id"] = "fiches-exercices"

        titre = soup.new_tag("h2")
        titre["class"] = "section-title"
        titre.append("Fiches d'exercices corriges")
        bloc.append(titre)

        st = soup.new_tag("p")
        st["class"] = "section-subtitle"
        total = sum(stats(EXOS / p.name)[1] for p in sorted(LECONS.glob("*.html"))
                    if (EXOS / p.name).exists())
        st.string = (f"{total} exercices classes par difficulte croissante, "
                     "de l'application directe au niveau concours, "
                     "avec corriges detailles")
        bloc.append(st)

        grille = soup.new_tag("div")
        grille["class"] = "quick-access"
        for p in sorted(LECONS.glob("*.html")):
            e = EXOS / p.name
            if not e.exists():
                continue
            s = BeautifulSoup(p.read_text(encoding="utf-8"), "html.parser")
            h1 = s.select_one(".lesson-hero h1")
            titre_ch = h1.get_text(strip=True) if h1 else p.stem
            num = p.name[:2].lstrip("0") or "0"

            carte = soup.new_tag("a", href=f"exercices/{p.name}")
            carte["class"] = "qa-card"
            for cls, txt in (("qa-label", f"Chapitre {num}"),
                             ("qa-title", titre_ch),
                             ("qa-sub", f"{stats(e)[1]} exercices corriges")):
                sp = soup.new_tag("span"); sp["class"] = cls; sp.string = txt
                carte.append(sp)
            grille.append(carte)
        bloc.append(grille)
        pied.insert_before(bloc)
        print("section « Fiches d'exercices » ajoutee")

    INDEX.write_text(str(soup), encoding="utf-8")
    print(f"index.html mis a jour ({modifiees} boutons « Exercices » ajoutes)")


if __name__ == "__main__":
    main()
