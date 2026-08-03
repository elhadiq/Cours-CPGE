#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Insere <script src=".../assets/theme.js"></script> dans le <head> de toutes
les pages du manuel, juste apres la feuille de style.

Le script est charge de facon SYNCHRONE (pas de defer, pas d'async) : il pose
data-theme sur <html> avant le premier rendu, ce qui evite le flash blanc.

Idempotent : relancer le script ne cree pas de doublon.

Usage :  python3 tools/ajoute_theme.py
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# l'ordre des attributs varie selon que la page a ete ecrite a la main ou
# re-serialisee par BeautifulSoup : on accepte les deux.
BALISE_STYLE = re.compile(
    r'<link[^>]*href="([^"]*assets/style\.css)"[^>]*>'
)


def traite(path: Path) -> str:
    html = path.read_text(encoding="utf-8")

    if "assets/theme.js" in html:
        return "deja present"

    m = BALISE_STYLE.search(html)
    if not m:
        return "FEUILLE DE STYLE INTROUVABLE"

    chemin = m.group(1).replace("style.css", "theme.js")
    script = f'<script src="{chemin}"></script>'
    fin = m.end()
    html = html[:fin] + script + html[fin:]

    path.write_text(html, encoding="utf-8")
    return "ok"


def main() -> None:
    pages = ([ROOT / "index.html"]
             + sorted((ROOT / "lecons").glob("*.html"))
             + sorted((ROOT / "exercices").glob("*.html")))

    compte = {"ok": 0, "deja present": 0}
    for p in pages:
        if not p.exists():
            continue
        r = traite(p)
        compte[r] = compte.get(r, 0) + 1
        if r not in ("ok", "deja present"):
            print(f"  ! {p.relative_to(ROOT)} : {r}")

    for etat, n in compte.items():
        print(f"  {n:>3} page(s) : {etat}")


if __name__ == "__main__":
    main()
