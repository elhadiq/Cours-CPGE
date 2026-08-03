#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Finalisation des pages pour la publication web (GitHub Pages) :

  * favicon SVG ;
  * <meta name="description"> propre a chaque page ;
  * balises Open Graph / Twitter (apercu correct quand un lien est partage) ;
  * <meta name="author"> et <link rel="canonical">.

Idempotent : relancer le script ne cree pas de doublon.

Usage :  python3 tools/finalise_web.py
"""
from __future__ import annotations

import re
from pathlib import Path

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent.parent

# Adresse publique du site. Le nom du depot GitHub determine le chemin :
#   depot « MPSI-TSI-PCSI »  ->  https://elhadiq.github.io/MPSI-TSI-PCSI
#   depot « sup »            ->  https://elhadiq.github.io/sup
#   depot « elhadiq.github.io » -> https://elhadiq.github.io
# Changer cette seule ligne puis relancer le script suffit a tout mettre a jour.
SITE = "https://elhadiq.github.io/MPSI-TSI-PCSI"

AUTEUR = "Pr. Zouhair El Hadiq"


def prefixe(path: Path) -> str:
    """Chemin relatif vers assets/ depuis la page."""
    return "" if path.parent == ROOT else "../"


def chemin_public(path: Path) -> str:
    rel = path.relative_to(ROOT).as_posix()
    return "/" if rel == "index.html" else "/" + rel


def description(soup: BeautifulSoup, path: Path) -> str:
    h1 = soup.select_one(".lesson-hero h1") or soup.select_one(".hero h1")
    sub = soup.select_one(".lesson-hero .lesson-sub")
    label = soup.select_one(".lesson-hero .lesson-label")

    if path.name == "index.html":
        return ("Manuel d'informatique pour la CPGE MPSI, PCSI et TSI : 23 chapitres "
                "de cours, 184 exercices corriges et 23 visualisations interactives. "
                "Python, algorithmique, structures de donnees et calcul scientifique.")

    titre = h1.get_text(strip=True) if h1 else path.stem
    partie = label.get_text(" ", strip=True) if label else ""
    detail = sub.get_text(" ", strip=True) if sub else ""
    txt = f"{titre} — {partie}. {detail}."
    txt = re.sub(r"\s+", " ", txt)
    # entites HTML eventuellement presentes en clair dans le texte source
    for avant, apres in (("&middot;", "·"), ("&mdash;", "—"), ("&amp;", "&")):
        txt = txt.replace(avant, apres)
    txt = txt.replace(" .", ".")
    txt = re.sub(r"\.{2,}", ".", txt)          # evite les « .. » en fin de phrase
    return txt.strip()


def pose(soup: BeautifulSoup, head, nom: str, attrs: dict) -> bool:
    """Cree ou met a jour la balise. Renvoie True si le head a change."""
    cle = "name" if "name" in attrs else ("property" if "property" in attrs else "rel")
    existante = head.find(nom, attrs={cle: attrs[cle]})
    if existante is not None:
        # on rafraichit le contenu s'il a change (description, titre, url...)
        champ = "content" if nom == "meta" else "href"
        if existante.get(champ) == attrs.get(champ):
            return False
        existante[champ] = attrs[champ]
        return True
    head.append(soup.new_tag(nom, attrs=attrs))
    return True


def traite(path: Path) -> int:
    soup = BeautifulSoup(path.read_text(encoding="utf-8"), "html.parser")
    head = soup.head
    if head is None:
        return 0

    p = prefixe(path)
    titre = soup.title.string if soup.title else "Informatique MPSI/PCSI/TSI"
    desc = description(soup, path)
    url = SITE + chemin_public(path)
    n = 0

    n += pose(soup, head, "link", {"rel": "icon", "type": "image/svg+xml",
                                   "href": f"{p}assets/favicon.svg"})
    n += pose(soup, head, "link", {"rel": "canonical", "href": url})
    n += pose(soup, head, "meta", {"name": "description", "content": desc})
    n += pose(soup, head, "meta", {"name": "author", "content": AUTEUR})
    n += pose(soup, head, "meta", {"name": "theme-color", "content": "#026573"})
    n += pose(soup, head, "meta", {"property": "og:type", "content": "website"})
    n += pose(soup, head, "meta", {"property": "og:site_name",
                                   "content": "Informatique MPSI/PCSI/TSI"})
    n += pose(soup, head, "meta", {"property": "og:title", "content": titre})
    n += pose(soup, head, "meta", {"property": "og:description", "content": desc})
    n += pose(soup, head, "meta", {"property": "og:url", "content": url})
    n += pose(soup, head, "meta", {"property": "og:locale", "content": "fr_FR"})
    n += pose(soup, head, "meta", {"name": "twitter:card", "content": "summary"})

    if n:
        path.write_text(str(soup), encoding="utf-8")
    return n


def sitemap(pages: list[Path]) -> None:
    """Plan du site, pour l'indexation par les moteurs de recherche."""
    from datetime import date
    aujourdhui = date.today().isoformat()

    lignes = ['<?xml version="1.0" encoding="UTF-8"?>',
              '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for p in pages:
        if p.name == "404.html":
            continue                       # une page d'erreur ne s'indexe pas
        priorite = "1.0" if p.name == "index.html" else "0.8"
        lignes += ["  <url>",
                   f"    <loc>{SITE}{chemin_public(p)}</loc>",
                   f"    <lastmod>{aujourdhui}</lastmod>",
                   f"    <priority>{priorite}</priority>",
                   "  </url>"]
    lignes.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(lignes) + "\n", encoding="utf-8")

    (ROOT / "robots.txt").write_text(
        "User-agent: *\n"
        "Allow: /\n\n"
        f"Sitemap: {SITE}/sitemap.xml\n",
        encoding="utf-8")


def main() -> None:
    pages = ([ROOT / "index.html"]
             + sorted((ROOT / "lecons").glob("*.html"))
             + sorted((ROOT / "exercices").glob("*.html")))
    pages += [p for p in (ROOT / "404.html",) if p.exists()]

    total = modifiees = 0
    for p in pages:
        if not p.exists():
            continue
        n = traite(p)
        total += n
        modifiees += 1 if n else 0

    print(f"  {modifiees} page(s) enrichie(s), {total} balise(s) ajoutee(s)")

    sitemap([p for p in pages if p.exists()])
    print(f"  sitemap.xml ({len([p for p in pages if p.name != '404.html'])} URL) "
          "et robots.txt generes")


if __name__ == "__main__":
    main()
