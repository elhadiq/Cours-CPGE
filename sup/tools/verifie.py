#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Verification du manuel :
  1. HTML bien forme, balises equilibrees, pas de video residuelle ;
  2. liens internes valides ;
  3. presence des elements pedagogiques (sections, exercices, corriges, viz) ;
  4. code JavaScript des visualisations : parentheses / accolades equilibrees ;
  5. statistiques globales.

Usage :  python3 tools/verifie.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent.parent
LECONS = ROOT / "lecons"
EXOS = ROOT / "exercices"

erreurs: list[str] = []
avertissements: list[str] = []


def verifie_html(path: Path) -> dict:
    html = path.read_text(encoding="utf-8")
    soup = BeautifulSoup(html, "html.parser")
    rel = path.relative_to(ROOT)

    infos = {
        "fichier": str(rel),
        "octets": len(html.encode("utf-8")),
        "texte": len(soup.get_text()),
        "sections": len(soup.find_all("section", class_="lesson-page")),
        "exos": len(soup.find_all("div", class_="exo")),
        "corriges": len(soup.find_all("details", class_="sol")),
        "viz": len(soup.find_all("div", class_="viz")),
        "boites": len(soup.find_all("div", class_="box")),
        "code": len(soup.find_all("pre")),
        "maths": html.count("\\(") + html.count("\\["),
    }

    # 1. pas de video residuelle
    for mot in ("iframe", "youtube", "vimeo", "<video"):
        if mot in html.lower():
            erreurs.append(f"{rel} : contient encore « {mot} »")

    # 2. structure minimale
    if not soup.find("title"):
        erreurs.append(f"{rel} : pas de <title>")
    if not soup.find("main", class_="lesson-content"):
        erreurs.append(f"{rel} : pas de <main class='lesson-content'>")
    if 'charset="utf-8"' not in html.lower():
        erreurs.append(f"{rel} : encodage non declare")

    # 3. balises equilibrees (re-serialisation stable)
    resoupe = BeautifulSoup(str(soup), "html.parser")
    if len(resoupe.find_all(True)) != len(soup.find_all(True)):
        erreurs.append(f"{rel} : structure HTML instable (balises mal fermees ?)")

    # 4. liens internes
    for a in soup.find_all("a", href=True):
        href = a["href"]
        if href.startswith(("http", "#", "mailto:")):
            continue
        cible = (path.parent / href).resolve()
        if not cible.exists():
            erreurs.append(f"{rel} : lien casse vers {href}")

    # 5. feuille de style et MathJax
    if not soup.find("link", href=re.compile(r"style\.css")):
        erreurs.append(f"{rel} : feuille de style absente")
    if infos["maths"] > 0 and "MathJax" not in html:
        erreurs.append(f"{rel} : formules LaTeX sans MathJax")

    # 6. JavaScript : equilibrage des delimiteurs
    for i, script in enumerate(soup.find_all("script")):
        code = script.string or ""
        if "function" not in code:
            continue
        for ouvrant, fermant, nom in (("{", "}", "accolades"),
                                      ("(", ")", "parentheses"),
                                      ("[", "]", "crochets")):
            if code.count(ouvrant) != code.count(fermant):
                erreurs.append(
                    f"{rel} : script #{i}, {nom} desequilibrees "
                    f"({code.count(ouvrant)} vs {code.count(fermant)})"
                )

    # 7. avertissements de qualite
    if "lecons" in str(rel):
        if infos["sections"] == 0:
            erreurs.append(f"{rel} : aucune section de cours")
        if infos["texte"] < 6000:
            avertissements.append(f"{rel} : contenu court ({infos['texte']} car.)")
        if not soup.find("div", class_="keypoints"):
            avertissements.append(f"{rel} : pas d'encadre « L'essentiel »")
        if not soup.find("div", class_="exo-banner"):
            erreurs.append(f"{rel} : pas de lien vers la fiche d'exercices")
    else:
        if infos["exos"] != infos["corriges"]:
            erreurs.append(
                f"{rel} : {infos['exos']} exercices mais {infos['corriges']} corriges"
            )
        if infos["exos"] < 6:
            avertissements.append(f"{rel} : seulement {infos['exos']} exercices")

    return infos


def main() -> None:
    lecons = sorted(LECONS.glob("*.html"))
    exos = sorted(EXOS.glob("*.html"))

    if len(lecons) != len(exos):
        erreurs.append(
            f"{len(lecons)} lecons mais {len(exos)} fiches d'exercices"
        )

    print("=" * 96)
    print(f"{'FICHIER':<50}{'Ko':>7}{'sect':>6}{'exos':>6}"
          f"{'viz':>5}{'box':>6}{'code':>6}{'math':>7}")
    print("=" * 96)

    totaux = {k: 0 for k in
              ("octets", "texte", "sections", "exos", "corriges",
               "viz", "boites", "code", "maths")}

    for path in lecons + exos:
        i = verifie_html(path)
        for k in totaux:
            totaux[k] += i[k]
        print(f"{i['fichier']:<50}{i['octets']/1024:>7.1f}{i['sections']:>6}"
              f"{i['exos']:>6}{i['viz']:>5}{i['boites']:>6}"
              f"{i['code']:>6}{i['maths']:>7}")

    print("=" * 96)
    print(f"{'TOTAL':<50}{totaux['octets']/1024:>7.0f}{totaux['sections']:>6}"
          f"{totaux['exos']:>6}{totaux['viz']:>5}{totaux['boites']:>6}"
          f"{totaux['code']:>6}{totaux['maths']:>7}")
    print()
    print(f"  {len(lecons)} chapitres de cours, {len(exos)} fiches d'exercices")
    print(f"  {totaux['sections']} sections de cours")
    print(f"  {totaux['exos']} exercices, {totaux['corriges']} corriges")
    print(f"  {totaux['viz']} visualisations interactives")
    print(f"  {totaux['boites']} encadres pedagogiques")
    print(f"  {totaux['code']} blocs de code")
    print(f"  {totaux['maths']} formules mathematiques")
    print(f"  {totaux['texte']:,} caracteres de contenu".replace(",", " "))
    print()

    if avertissements:
        print(f"--- {len(avertissements)} avertissement(s) ---")
        for a in avertissements:
            print(f"  ! {a}")
        print()

    if erreurs:
        print(f"--- {len(erreurs)} ERREUR(S) ---")
        for e in erreurs:
            print(f"  X {e}")
        sys.exit(1)

    print("Aucune erreur. Le manuel est coherent.")


if __name__ == "__main__":
    main()
